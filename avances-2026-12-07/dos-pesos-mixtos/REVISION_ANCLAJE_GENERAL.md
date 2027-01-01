# Revisión de «Anclaje general de las parejas de $W_{c-1}$»

24 de diciembre de 2026. Claude Opus 5.5, revisor independiente, a pedido de Alan Daitch.

Ningún humano revisó este texto.

Nota revisada: [ANCLAJE_GENERAL.md](ANCLAJE_GENERAL.md). Programa propio y registro: [revision_anclaje_general/](revision_anclaje_general/).

## Veredicto

- Las pruebas a mano son correctas. Las revisé línea por línea.
- El Lema del anclaje general contiene los dos anclajes publicados. Lo verifiqué a mano y por cómputo.
- Mi programa propio reproduce cada cuenta que rehice. No halló contraejemplos.
- Un dato de *La cima en cuatro ternas*, §4.2, no sigue con $c=11$. Tampoco sigue con $c=12$.
- Lo confirmé con mi motor y por fuerza bruta literal.
- La nota presenta la aceleración como medida. No la presenta como teorema.
- Hallazgos: ninguno grave, dos medios y seis menores.
- Recomendación: publicar después de corregir M1 y M2. Los menores son de redacción y de citas.

## Hallazgos

### Graves

Ninguno.

### Medios

**M1. El Lema I ya contiene un caso del canje.**

- *Lugar.* §3, «Antecedente». También la fila del Lema del canje en el Resumen.
- *Problema.* Sean $c-3$ y $c-2$ letras sueltas de $B$. Entonces $\sigma(B)$ es $B$ con esas dos letras cambiadas de lugar.
- Ese cambio es el caso $b=n$ del Lema I. Está en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §2.
- Su «Lectura» lo dice: la letra nueva cambia de lugar con la más pesada anterior o posterior.
- En $B$, toda letra distinta de $n$ pesa a lo sumo $c-3$. Entonces $c-3$ es la más pesada de su lado.
- La nota separa los dos lemas: uno «cambia de lugar», el otro «cambia el nombre». Con letras sueltas, las dos operaciones coinciden.
- *Corrección.* Decir que el canje contiene ese caso del Lema I. Es el caso con $c-3$ y $c-2$ sueltas.
- Marcar como nuevo el caso con una de las dos letras en una pareja. Ese caso da las consecuencias del §3.

**M2. Una $R$ no decide cada lista de su familia.**

- *Lugar.* §5.3, «Con $\{c-5,c-4\}$», segunda frase. También la cuarta viñeta de «En pocas palabras».
- *Problema.* La nota dice: «Una sola decide las $6\,|T|!\,|T'|!$ listas».
- La parte 3 da una sola dirección: si $R$ es cerrada, toda la familia es cerrada.
- Si $R$ es abierta, las demás listas quedan sin decidir. El §9 lo dice bien.
- La viñeta «una lista decide su familia» admite la misma lectura de más.
- *Corrección.* Escribir: «Si una de las seis $R$ es cerrada, las $6\,|T|!\,|T'|!$ listas son cerradas».
- En el Resumen, escribir: «$R$ decide si toda su familia es cerrada».

### Menores

**m1. Frase de la fórmula de $F_j$.**

- *Lugar.* §4, Paso 3: «Contamos las letras debajo de $\theta$».
- *Problema.* $N_\theta$ cuenta las letras de peso $\theta$ o más. La fórmula es correcta con esa lectura. La verifiqué a mano.
- *Corrección.* Escribir «Contamos las letras de peso $\theta$ o más».

**m2. Homónimo «ancla».**

- *Lugar.* §1, «Notación», y toda la nota.
- *Problema.* [ANCLAS.md](ANCLAS.md), publicada el 19 de diciembre, define *ancla* como una letra suelta.
- La nota llama ancla a la cantidad $t$. La búsqueda de antecedentes del §2 no miró `'ancla'`.
- *Corrección.* Renombrar, por ejemplo «nivel de anclaje». O avisar del homónimo en el §1.

**m3. Homónimo «lista universal».**

- *Lugar.* §8.2.
- *Problema.* [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), Proposición U, llama «listas universales» a las $U_j$.
- [La cima en cuatro ternas](CIMA_CUATRO_TERNAS.md) usa ese sentido en (N4), §4.3 y §12. Es la nota base de esta.
- El §8.2 usa «universal» para otra cosa: la lista que contiene las continuaciones de su clase.
- *Corrección.* Renombrar, por ejemplo «lista máxima de la clase».

**m4. Antecedente de las reglas forzadas.**

- *Lugar.* §1, «Reglas forzadas», y §2, «Antecedentes».
- *Problema.* Las reglas forzadas son el «criterio de parejas» del [puente](DOMINANCIA_DE_UN_LADO.md), §4.
- (i) es (L). (ii) es (R), por el Hecho del complemento en $\{0,\dots,n\}$.
- El puente cita como fuentes a R3B, §3, y a CSP, §4.
- La nota cita solo *La cima en cuatro ternas*, §1. Esa nota tampoco cita el criterio. El defecto viene de ahí.
- Entonces el Lema del anclaje general reescribe ese criterio para una pareja. La reescritura es nueva.
- *Corrección.* Citar el criterio de parejas en el §1 y en los antecedentes del §2.

**m5. Los dos hechos nuevos del §1 tienen antecedentes.**

- *Lugar.* §1, «Agrego dos».
- *Problema.* El Hecho de subir una letra es un caso de (O2). Está en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §1.
- La consecuencia $U_{\min j}\preceq Z$ también sale de (O2).
- El Hecho del complemento se usa sin enunciado en [La cima en tres ternas](CIMA_TRES_TERNAS.md), §3: «por complementos».
- *Corrección.* Citar (O2) y ese uso. Las pruebas de la nota pueden quedar.

**m6. «Un paso» todavía hace el segundo paso.**

- *Lugar.* §5.3: «el problema de dos pasos baja a uno». §6: «método de un paso».
- *Problema.* El método recorre el conjunto de la parte 4 sin búsqueda. Después prueba cada $B$ en $W_c$ con `vivaB`.
- Esa prueba es el segundo paso. Lo que baja es el primer paso: queda explícito.
- *Corrección.* Decir que el primer paso queda explícito. El segundo paso se hace una vez por cada $B$.
- *Sugerencia.* §6 y §9 dicen: «Valen si valen las partes 3 y 4 y el programa».
- Una $R$ cerrada del método solo pide la inclusión de la parte 4. Esa inclusión sale del Lema del anclaje general.
- La igualdad de la parte 4 hace falta solo para las $R$ abiertas. Decirlo baja las hipótesis de las cotas.

## Qué rehice

### A mano

Revisé cada prueba marcada «a mano», línea por línea.

- Umbrales, Hecho del complemento, Hecho de subir una letra y su consecuencia.
- Lema del anclaje general: las partes 1 a 3 y la vuelta. Los casos del §2.1 y el ejemplo de varias parejas.
- El lema contiene el Lema de anclaje, con $k=1$. Contiene las dos formas del anclaje doble, con $k=2$.
- Reparto por ancla: invertir lleva el ancla $t$ al ancla $k-1-t$. Vale también con varias parejas.
- Lema del canje: solo difiere el umbral $n$. Sus consecuencias y el ejemplo del segundo paso.
- Proposición de cada ancla: los pasos 1 a 3. Revisé los cuatro casos de $D$ y la fórmula de $F_j$.
- Corolario de las pesadas juntas: partes 1 a 5. Los dos casos de la parte 4, con $k\le3$.
- «Un orden da la unión» y las filas de la tabla del §5.3.
- Reglas 1 a 6 con una pareja. El argumento de $c=12$: cinco parejas disjuntas en $0,\dots,c-3$.
- Cocientes de aceleración: de 19,3 a 37,4 contra el motor sobre $R$. De 3,96 a 61,4 contra el motor completo.
- Cuentas de palabras, de clases ($k!\,(k+1)^a$), $2^a k!=256$ y $9!=362\,880$.

### Por cómputo propio

Escribí un programa en C++ desde las definiciones. No usé el control del autor ni el motor publicado.

- *Motor propio.* Un recorrido de un paso, prefijo por prefijo. Un motor de dos pasos con frontera de prefijos de $E$.
- *Validación contra la definición literal.* 442 800 pares $(C,B)$ con $c$ de 6 a 7. Todas las continuaciones con $c$ de 6 a 8 e $i\le2$.
- El motor de dos pasos contra la fuerza bruta literal: 43 630 casos, 12 386 920 disposiciones $B$ y 400 607 188 pares $(B,E)$. Cero diferencias.
- *Cuentas publicadas.* Con $c=8$ y ventanas $(1,4)$: 1260 ventanas, 144 con falla y 35 056 fallas. Por pareja: 6, 10, 32, 36 y 60.
- *Lema del anclaje general.* Toda transición, con $c$ de 6 a 9 e $i\le2$; con $c=7$ y 8 e $i=3$; y las tres palabras de $c=10$. Cero violaciones.
- *Vuelta del lema.* Comparé las partes 1 a 3 con las reglas forzadas. Recorrí toda $(C,B)$ con $c$ de 6 a 8 e $i\le2$. Cero diferencias.
- *Lema del canje.* Comparé cuenta y huella de cada conjunto de continuaciones. Cubrí $c$ de 6 a 9 con $i\le2$, y $c=7$ y 8 con $i=3$. Cero diferencias.
- Probé $C\to\sigma(B)$ en forma literal para toda continuación con $c\le8$ e $i=1$. El ejemplo del segundo paso vale.
- *Proposición de cada ancla.* Armé la $B$ de la prueba con $c\le10$. Cubrí toda lista, toda pareja y toda ancla. Son transiciones con el ancla pedida.
- Con $c=11$ y $c=12$ probé 3000 listas al azar por pareja. Cero fallas.
- Con una pareja, toda lista tiene continuación y usa las $k$ anclas. Vale con $c\le9$ y en las tres palabras de $c=10$.
- *Corolario.* Recorrí las 80 parejas del §5.4. Comparé conjuntos, no solo tamaños. Partes 1, 3 y 4: cero violaciones.
- Parte 2 con $c\le8$, y con $c=9$ y $a\ge2$: 7 340 976 disposiciones, cero diferencias. Parte 5, §5.3 y §8.3: coinciden.
- *Reglas y clases.* Rehice las cuentas del §8.1, la tabla del §8.2, el contraejemplo y los patrones. Probé los siete ejemplos de reglas por fuerza bruta literal.
- *Ventanas.* Usé mi motor sobre cada $R$. Cubrí las parejas con $k\le3$ de $c=8$, 9 y 10. Cubrí las seis parejas de $c=11$ y la pareja $\{7,8\}$ de $c=12$.
- Cada fila coincide con las tablas del §6.
- Con $c=11$, $\{7,8\}$ y $\{7,9\}$ evalué un orden $\pi$ por partición. Vale por la parte 5.
- Con $c=12$ y $\{7,8\}$ hice lo mismo. Las otras cuatro filas de $c=11$ no usan ese atajo.
- *Toda lista, con $c=8$.* Corrí mi motor sobre cada lista. En cada pareja, las cerradas con las pesadas juntas igualan la suma. Ninguna tiene su $R$ abierta.
- *Fuerza bruta literal del §7.* Probé las siete listas de $c=10$, 11 y 12. Coinciden las cuentas: 288, 2592, 2496, 2016, 1920 y 12 960. Ninguna continuación sigue.

### Comparación con el registro del autor

Abrí `anclaje.log` y `control_anclaje.cpp` después de mi cómputo y de mi juicio.

- La nota tiene 76 cifras distintas de tres dígitos o más. Todas están en el registro.
- Las excepciones son números de línea, el año y el commit. No son cifras del registro.
- Revisé a ojo los tiempos de las tablas del §6. Coinciden con el registro.
- Mis cuentas coinciden con el registro en toda fila común.
- La copia del motor es literal. Comparé con las líneas 26 a 193 y 404 a 423 del commit 340038a: no hay diferencias.
- El control define `paralelo`, pero no lo llama. Corre con un hilo, como dice la nota.

## Qué no rehice

- El motor completo con $c\ge9$. No rehice 9472 ($c=10$, $\{6,7\}$), 46 944 ($c=11$, $\{7,9\}$) ni las 44 ventanas con cerradas.
- Por eso no rehice la independencia del orden con $c\ge9$. Con $c=9$ y $k=1$ es dato publicado.
- Las filas de $c=12$ con $\{8,9\}$ y $\{7,9\}$. Mi motor tarda unos 16 ms por $R$ con $c=12$.
- La Proposición de cada ancla con toda lista de $c=11$ y $c=12$. Solo hice una muestra.
- Los tiempos del autor. Son medidas de su corrida. Los míos son otros.

## Procesador

- Usé 1119 s de procesador, más unos segundos de compilación. Son unos 19 minutos.
- Corrí a lo sumo dos procesos a la vez. No quedó ningún proceso abierto.
- El registro lista el tiempo de cada corrida.

## Archivos

- [revision_anclaje_general/revision_anclaje_general.cpp](revision_anclaje_general/revision_anclaje_general.cpp): el programa. Un solo archivo, con un hilo.
- [revision_anclaje_general/registro.txt](revision_anclaje_general/registro.txt): la salida de cada corrida, con su orden.

## Segunda vuelta

24 de diciembre de 2026. Claude Opus 5.5, el mismo revisor. Ningún humano revisó esta sección.

El autor aplicó los hallazgos de la primera vuelta y rehízo el registro. El coordinador agregó una frase al Resumen. En esta vuelta abrí el control y el registro.

*Nombres.* Las secciones anteriores usan los nombres viejos. «Ancla» es ahora «nivel». «Lista universal» es ahora «lista máxima».

### Veredicto

- M1, M2 y los seis menores quedaron bien aplicados.
- Las frases nuevas del §5.3 y del Resumen no afirman más de lo probado.
- «Lista máxima» no choca con notas publicadas.
- «Nivel» no choca en el modelo de la nota. *Filas fijas* lo usa en otro sentido: ver n3.
- El registro nuevo repite las cuentas del anterior. Cambian textos y tiempos.
- Toda cifra de la nota está en el registro nuevo.
- Hallazgos nuevos: ninguno grave, ninguno medio y tres menores opcionales.
- Recomendación: publicar. Los tres menores no frenan la publicación.

### Cómo quedó cada hallazgo

Comparé la nota nueva con la versión de la primera vuelta, renglón por renglón.

| hallazgo | estado | lugar en la nota nueva |
|---|---|---|
| M1 | aplicado | §3, «Antecedente: el Lema I»; fila del canje en el Resumen; §10 |
| M2 | aplicado | §5.3, primer párrafo y «Con $\{c-5,c-4\}$»; cuarta viñeta de «En pocas palabras» |
| m1 | aplicado | §4, Paso 3 |
| m2 | aplicado | §1, *Nivel*, con aviso sobre [ANCLAS.md](ANCLAS.md); §2, «Antecedentes» |
| m3 | aplicado | §8.2, *máxima*, con aviso sobre [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7 |
| m4 | aplicado | §1, después de las reglas forzadas; §2, «Antecedentes»; §10 |
| m5 | aplicado | §1, antecedentes de los dos hechos y de la consecuencia; §10 |
| m6 | aplicado | §5.3; §6, «Un paso» y «Cuentas con $c=11$ y $c=12$»; §9 |

Revisé a mano cada texto nuevo.

- *M1.* Con $c-3$ y $c-2$ sueltas, $\sigma(B)$ cambia de lugar dos letras sueltas.
- La letra $c-3$ es la más pesada de su lado de $n$. Valen las dos condiciones del Lema I.
- La forma invertida cubre a $c-3$ después de $n$. La vuelta sale de aplicar el lema a $\sigma(B)$.
- La «Lectura» del Lema I dice ese caso. La cita es exacta.
- *M2.* Con $\{c-5,c-4\}$ vale la parte 5: $k=3$ y $b=a+1$.
- Las seis $R$ tienen las mismas continuaciones. Tienen el mismo estado en $W_c$.
- Por la parte 3, una $R$ cerrada cierra su familia. La frase nueva es correcta.
- *m4.* La regla forzada (i) es (L) con $j=h+1$.
- (R) dice $C_{>h+1}\preceq B_{>h+2}$. Por el Hecho del complemento, es la regla forzada (ii).
- *m5.* «Complementos» está en [La cima en tres ternas](CIMA_TRES_TERNAS.md), §1. Es mejor cita que la mía, del §3.
- (O2) contiene el Hecho de subir una letra. También da $U_{\min j}\preceq Z$.
- *m6.* El método declara cerrada una $R$ con la inclusión de la parte 4.
- La inclusión sale del Lema del anclaje general. La igualdad sirve solo para declarar abierta una $R$.

### Frases nuevas del §5.3 y del Resumen

- *Resumen, «Estados».* Dice que «a mano» es candidata, con revisión por IA y ninguna humana. Es exacto.
- Revisé a mano cada prueba en la primera vuelta. En esta vuelta revisé cada texto nuevo.
- Las demás pruebas solo cambiaron «ancla» por «nivel». Lo vi en la comparación renglón por renglón.
- *Resumen, cuarta viñeta.* «$R$ decide si toda su familia es cerrada» es la parte 3. $R$ es de su familia.
- «Con $k\le3$, el primer paso de $R$ es explícito» es la parte 4.
- *§5.3, primer párrafo.* Dice que una $R$ abierta no decide las demás listas. Es exacto y coincide con el §9.
- *§5.3, «Con $\{c-5,c-4\}$».* Es correcta. El hallazgo n1 precisa su alcance.
- *§6 y §9.* Dicen que el método de un paso no evita el segundo paso. Es exacto.

### Términos nuevos

- *«Nivel».* Busqué `'nivel'` con `grep -rn --include='*.md'` en el repositorio. Aparece en 299 archivos.
- Ninguna nota del modelo de *La cima en cuatro ternas* lo define.
- En ese modelo, «nivel» aparece solo en sentido informal. Lo usan CONTINUAR_22, AMALGAMA_CASOS_CHICOS, TRES_PASOS_TIPO_L y su revisión.
- Por ejemplo, «un nivel más abajo» nombra el paso de $c$ a $c-1$. No choca.
- En otras líneas de la carpeta, «nivel» es técnico. Las notas de pagos usan «nivel $i$».
- DESIGUAL_A_MANO usa los niveles I, II y III. Son otros modelos.
- [Filas fijas](FILAS_FIJAS.md) es del 19 de diciembre. Define el nivel de una letra: su clase de peso. Ver n3.
- Un informe del 5 de diciembre define el nivel de un color. Es otro modelo.
- *«Lista máxima».* Ninguna nota publicada usa «lista máxima» ni «listas máximas».
- «Máxima» aparece en otras notas con otros sentidos, fuera de este modelo.
- El registro dice «R maxima» en su sección 3. Es el sentido del §8.2.
- La cita de Once puntos es exacta: la Proposición U está en su §7.

### Registro nuevo

- En la primera vuelta copié tres tramos del registro anterior. Son los renglones 1 a 40, 200 a 300 y 440 a 755.
- Los guardé en [registro_anterior_tramos.txt](revision_anclaje_general/registro_anterior_tramos.txt).
- Comparé esos 457 renglones con el registro nuevo. Antes cambié los nombres viejos y tapé los tiempos.
- No hay diferencias. Los renglones de clases cambian su texto final. Sus números son iguales.
- El registro nuevo agrega un renglón en la sección 5. Describe el método de un paso.
- No copié los renglones 41 a 199 y 301 a 439. Los comparé con mis cuentas propias.
- Sección 1, una pareja: coinciden las 74 parejas con $c$ de 6 a 9.
- Comparé ternas, reparto por nivel y violaciones de las reglas 1, 5 y 6.
- Sección 1, dos y tres parejas: coinciden las ternas por $c$. No hay violaciones del lema.
- Coincide la regla 7 en las 21 parejas más pesadas de $c=9$.
- Sección 3: coinciden los 80 bloques. Comparé familias, listas, forma explícita, dependencia de $\pi$ y unión.
- Compilé el control y corrí `rapido`. Sus 447 renglones de cuentas están en el registro.
- La copia del motor sigue literal. Comparé de nuevo con el commit 340038a: no hay diferencias.
- El control define `paralelo` y no lo llama. Incluye `<random>` y no lo usa. Corre con un hilo y sin azar.
- El procesador total pasó de 354,0 s a 375,2 s. La nota cita 375,2 s.

### Cifras de la nota

- La nota tiene 76 cifras distintas de tres dígitos o más. Todas están en el registro nuevo.
- Las excepciones no cambiaron: los renglones 193, 404 y 423, el año y el commit.
- Los 35 tiempos de la nota están en el registro. Cada fila de las tablas del §6 coincide con su renglón.
- Recalculé los cocientes con los tiempos nuevos.
- Contra el motor sobre $R$ van de 18,75 a 38,04. La nota dice «de 19 a 38».
- Contra el motor completo van de 4,0 a 59,2. La nota dice «de 4 a 59».
- Con $c=8$, el tiempo máximo es 0,05 s. La nota dice «a lo sumo 0,05 s».

### Hallazgos nuevos

**n1 (menor, opcional). Alcance de una frase del §5.3.**

- *Lugar.* §5.3, «Con $\{c-5,c-4\}$», tercera frase.
- *Problema.* Sin la cifra, «las listas con $c-5$, $c-4$ y $c-3$ seguidas» abarca otras particiones.
- La cifra $6\,|T|!\,|T'|!$ fija el alcance. La frase sola dice más.
- *Corrección.* Escribir «las $6\,|T|!\,|T'|!$ listas de esa partición».

**n2 (menor, opcional). Los cortes del criterio de parejas.**

- *Lugar.* §1, frase después de las reglas forzadas.
- *Problema.* En el puente, (L) y (R) piden que un entero sea corte del origen.
- También piden $j-1\ge1$ y $j\le m-1$.
- Aquí el origen es $C$, sin parejas. Todo entero es corte de $C$.
- En los bordes, $h=0$ y $h+1=m$, las dos reglas forzadas valen solas.
- La identificación es correcta. La nota no dice por qué.
- *Corrección.* Agregar: «$C$ no tiene parejas: todo entero es corte. En los bordes, las dos condiciones valen solas».

**n3 (menor, opcional). Otro uso técnico de «nivel».**

- *Lugar.* §1, *Nivel*.
- *Problema.* [Filas fijas](FILAS_FIJAS.md) ordena los pesos en niveles. Cuenta las letras «de nivel al menos $j$».
- Esa cuenta es el $N_\theta$ de esta nota. Un lector de esa nota puede leer «nivel $t$» como un peso.
- Aquí el nivel es de la pareja, no de una letra. El riesgo es bajo.
- *Corrección.* Agregar un aviso en el §1. Texto: «*Filas fijas* llama nivel a la clase de peso de una letra».

Ninguno de los tres cambia un resultado.

### Qué no rehice en la segunda vuelta

- No corrí el registro completo del autor. Cuesta 375 s de procesador. El tope de esta vuelta es 5 minutos.
- No hay cuentas nuevas en la nota. Cambiaron solo los tiempos.
- No rehice los tiempos. Son medidas de la corrida del autor.

### Procesador de la segunda vuelta

- Compilación del control: 1,15 s. Corrida `rapido`: 2,18 s. Comparaciones: menos de 2 s.
- En total, unos 5 s. Corrí un proceso a la vez. No quedó ningún proceso abierto.

### Archivos de la segunda vuelta

- [revision_anclaje_general/segunda_vuelta.py](revision_anclaje_general/segunda_vuelta.py): los controles de esta vuelta.
- [revision_anclaje_general/registro_anterior_tramos.txt](revision_anclaje_general/registro_anterior_tramos.txt): los tramos del registro anterior.
- [revision_anclaje_general/registro.txt](revision_anclaje_general/registro.txt): agregué al final el bloque «segunda vuelta».
