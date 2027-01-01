# Revisión de «La cima de un primer prefijo malo en exactamente cuatro ternas»

24 de diciembre de 2026. Claude Opus 5.5, revisor independiente, a pedido de Alan Daitch.

Ningún humano revisó este texto.

Nota revisada: [CIMA_CUATRO_TERNAS.md](CIMA_CUATRO_TERNAS.md). Programa y salida: [revision_cima_cuatro_ternas/](revision_cima_cuatro_ternas/). Cito la salida como «registro del revisor, parte».

## Veredicto

- No hallé errores graves.
- Las pruebas marcadas «a mano» son correctas. Las revisé línea por línea.
- Recalculé con un programa propio cada cifra de la nota. Todas coinciden.
- Toda cifra de la nota está en el registro del autor. Una frase del §3.5 no tiene renglón.
- Hallé tres hallazgos medios. Ninguno cambia un lema ni una tabla.
- Hallé trece hallazgos menores: citas, palabras y precisión.
- Recomiendo publicar la nota después de corregir los tres medios.

## 1. Hallazgos graves

Ninguno.

## 2. Hallazgos medios

### M1. (N3) afirma más de lo que da el Lema de reducción

- *Lugar.* §2, (N3): «Alguno es una falla. Sale del Lema de reducción.»
- *Problema.* El Lema de reducción pasa «cerrada» al caso final. No pasa «tiene continuación».
- Quitar una letra genérica puede dejar muerta a una falla. Ejemplo por fuerza bruta literal (registro del revisor, n3):
  - $c=9$, $W_8=\{1,2\}\{3,4\}$ y $W_9=\{1,3\}\{2,4\}\{5,6\}\{7,8\}$. La letra 0 es genérica.
  - $C=1\,0\,3\,4\,2\,5\,6$ es una falla. Tiene 16 continuaciones. Ninguna sigue en $W_9$.
  - Su caso final: $c=8$, $W_7=\{0,1\}\{2,3\}$, $W_8=\{0,2\}\{1,3\}\{4,5\}\{6,7\}$ y $C=0\,2\,3\,1\,4\,5$.
  - Esa lista no tiene continuación. Está muerta.
- Partir una pareja de $C$ tampoco conserva continuaciones. El [relevo 22](CONTINUAR_22.md) da un ejemplo: $C=0\,[2\,3]\,1$ y $B=[0\,1]\,[3\,4]\,2$.
- Verifiqué ese ejemplo a mano. $C\to B$ vale. Las dos partidas de $C$ no tienen continuación.
- *Efecto.* Las conclusiones del §4.4 no cambian. Usan (N3) solo para no excluir.
- Con $i=1$ nada cambia. Toda lista tiene continuación: es el Hecho 8 del [puente](DOMINANCIA_DE_UN_LADO.md). Cerrada y falla coinciden.
- Con $i\ge2$, mirar solo las ventanas con falla pierde su justificación.
- *Corrección.* Escribir (N3) así: «El caso final de cada $C$ alcanzable es cerrado.»
- Quitar «Alguno es una falla», o marcarlo como pregunta abierta.

### M2. El resumen habla de toda cantidad de parejas

- *Lugar.* Resumen, «En pocas palabras», segunda viñeta.
- *Problema.* La frase cubre todo $i$. La nota mira solo $i$ de 1 a 4. Lo dicen el §1 y el §6.
- *Dato del revisor* (registro del revisor, extra.3; fuerza bruta literal). Con $i=5$ y $c=11$ hay una falla en una ventana final:
  - $W_{10}=\{0,3\}\{1,4\}\{2,7\}\{5,6\}\{8,9\}$ y $W_{11}=\{0,9\}\{1,5\}\{2,6\}\{3,4\}$.
  - $C=0\,3\,5\,6\,8\,7\,2\,1\,4$.
  - Es un solo ejemplo. No dice nada de (N4) con $i=5$, ni de $i\ge6$.
- *Corrección.* Escribir: «no excluye ninguna cantidad de parejas entre 1 y 4».

### M3. La exclusión de una pareja sale de (N2), no de la tabla del §4.3

- *Lugar.* §4.3, primera viñeta: «Con una pareja repite el dato del revisor». §4.4, punto 1: «(N4) la excluye».
- *Problema.* La tabla cuenta ventanas finales sin cadena desde ninguna $U_j$. Traduce (N4) solo en un caso: $c-3$ no es genérica en la ventana original.
- Si $c-3$ es genérica, la reducción la quita. Entonces toda $U_j$ baja a la misma lista: la creciente del caso final.
- En ese caso (N4) da solo esto: la lista creciente del caso final es cerrada.
- *Dato del revisor* (registro del revisor, extra.2). Con $(1,8)$ hay 120 ventanas finales sin cadena desde la lista creciente.
- Las 120 tienen cadena desde otra $U_j$. La tabla no las cuenta. (N4) con la reducción no las excluye.
- (N2) sí cubre ese caso. Es un dato sobre todos los casos, no solo los finales.
- Su revisión lo comprueba en forma directa con $c$ de 8 a 11.
- Además, la tabla cubre $i=1$ solo con $c=8$ y 9. El rango final llega a $c=12$.
- *Efecto.* El punto 1 sigue en pie por (N2). Los puntos 2 a 4 afirman existencias: no cambian.
- *Corrección.* §4.4, punto 1: «(N2) la excluye con $W_{c-2}$ sin parejas. Es un dato.»
- §4.3: «Con una pareja, la tabla coincide con (N2) en las ventanas finales con $c=8$ y 9.»
- Agregar una frase sobre $c-3$ genérica. Con $i\ge2$, la tabla da una cota inferior de las ventanas que pasan (N4).

## 3. Hallazgos menores

**m1. Reglas forzadas: la cita apunta a una sección sin revisar.**
- *Lugar.* §1, «Reglas forzadas».
- *Problema.* La cita dice «relevo 22, cuadro de dos ternas». La regla está en «Ideas y datos sin revisar».
- Esa sección dice: «Ninguna revisión la miró». Las pruebas a mano dependen de la regla.
- *Corrección.* Probar la regla en la nota. Basta esto:
  - Los prefijos del destino tienen tamaños distintos. Después de $V$ saltan a $|V|+2$.
  - El prefijo del origen de tamaño $|V|$ solo puede usar la regla (i) con $V$.
  - El de tamaño $|V|+1$ solo puede usar la regla (ii) con $V\cup\{a,b\}$.

**m2. «Algún $C$ alcanzable es una falla»: la cita no lo dice.**
- *Lugar.* §1, «Primer prefijo malo».
- *Problema.* [La cima en tres ternas](CIMA_TRES_TERNAS.md), §6, prueba solo que todo $C$ alcanzable es cerrado.
- El argumento de la falla está en [Dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md), §1, «Por qué contamos fallas».
- *Corrección.* Citar ese párrafo.

**m3. Prueba de I⁺: falta el prefijo $C_m$.**
- *Lugar.* §3.2, prueba de la Proposición I⁺.
- *Problema.* Recorre $C_k$ con $k<m$. Falta $C_m=C$. $B$ no tiene prefijo de tamaño $m$.
- *Corrección.* Agregar: «$C$ entero lo sirve $B$ entero por (ii)». Es la última frase de las reglas forzadas.

**m4. «No hay fallas» en el control del §3.4.**
- *Lugar.* §3.4, Control.
- *Problema.* «Falla» es un término de la nota. Con $c=8$ hay 21 168 fallas.
- El registro del autor, §9, dice «fallas de (a)=0 de (b)=0». Son comprobaciones sin error.
- La nota no define (a) ni (b). El §5.2 cita la comprobación (c).
- *Corrección.* Escribir «No hay discrepancias». Definir (a), (b) y (c).

**m5. §3.5: la inversión no tiene renglón en el registro.**
- *Lugar.* §3.5, Control: «La inversión cambia una forma por la otra».
- *Problema.* El registro del autor, §10, da solo las dos mitades. No da la inversión.
- Rehíce la comprobación. Vale con $c$ de 6 a 9 (registro del revisor, lemas.2).
- *Corrección.* Agregar el renglón al control.

**m6. Antecedente sin citar.**
- *Lugar.* §3.4 y §3.6.
- *Problema.* [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md), §2, «Patrón», ya muestra esta forma en datos, con tres parejas.
- Con $c=9$ y $W_8=\{6,7\}$, las cerradas son $T\,6\,T'$, con $T$ y $T'$ en cualquier orden.
- Con $c=10$ y $W_9=\{6,7\}$, son $T\,6\,7\,T'$ o $T\,7\,6\,T'$.
- Los lemas de anclaje son nuevos como pruebas. No hallé «anclaje» en las notas publicadas.
- *Corrección.* Citar el Patrón como antecedente. Sirve para la independencia del orden y los Corolarios A y B.

**m7. §3.6: el ejemplo no nombra su ventana.**
- *Lugar.* §3.6, «El límite en los datos».
- *Problema.* Hay dos ventanas antes del ejemplo. $C=0\,4\,6\,2\,3\,7\,1\,5$ es falla en las dos.
- Lo comprobé por fuerza bruta literal (registro del revisor, ejemplos.4).
- *Corrección.* Escribir: «Es falla en las dos ventanas».

**m8. §4.3: falta el rango de $j$.**
- *Lugar.* §4.3, definición de $U_j$.
- *Problema.* La Proposición U usa $0\le j\le c-3$: hay $j$ letras antes de $c-3$.
- En el §3.3, «lugar $r$» cuenta desde 1. La misma palabra tiene dos sentidos.
- *Corrección.* Escribir: «con $j$ letras antes de $c-3$, para $0\le j\le c-3$».

**m9. «Enunciado probado» se lee como «demostrado».**
- *Lugar.* §5.1, §5.2 y §5.4.
- *Problema.* Después viene «Es falso». Las notas publicadas no usan esa fórmula.
- *Corrección.* Escribir «Enunciado puesto a prueba».

**m10. §5.3: «como S₄».**
- *Lugar.* §5.3, Idea.
- *Problema.* S₄ no usa tipos de separación. El lema con parejas separadas es S₃′.
- Hay un argumento más directo. Los tipos 0000, 1100, 2110 y 3111 tienen fallas con $c=8$ y 9. Ningún criterio por tipo excluye todo $(1,4)$.
- Los tipos 2220, 3221 y 3333 no tienen fallas con $c=8$ ni 9. Un criterio parcial queda abierto.
- *Corrección.* Escribir «como S₃′» y dar el argumento directo.

**m11. §5.4: «Se conservan todas las fallas».**
- *Lugar.* §5.4, primera viñeta.
- *Problema.* La tabla cuenta ventanas que conservan alguna falla. No cuenta fallas.
- *Dato del revisor* (registro del revisor, extra.1). Insertamos la genérica de abajo en cada lugar de cada falla.
  - Con $i=1$: 35 056 fallas. Todas siguen fallas en algún lugar. En los siete lugares, 34 832.
  - Con $i=3$: 103 956 fallas. Todas siguen fallas en algún lugar. En los siete lugares, 50 384.
- *Corrección.* Escribir: «Las 144 y las 394 ventanas conservan alguna falla». Agregar el dato por listas, si sirve.

**m12. §5.4: «Coincide con §4.2».**
- *Lugar.* §5.4, última viñeta.
- *Problema.* Las ventanas del §5.4 tienen una letra genérica. No son finales. El §4.2 cuenta ventanas finales.
- *Corrección.* Escribir «Es coherente con §4.2» y aclarar la diferencia.

**m13. Resumen: falta «sola».**
- *Lugar.* Resumen, «En pocas palabras», tercera viñeta.
- *Problema.* El Corolario A pide que $\{c-3,c-2\}$ sea la única pareja de $W_{c-1}$.
- *Corrección.* Escribir: «Con la sola pareja $\{c-3,c-2\}$ en $W_{c-1}$».

## 4. Qué rehice

### A mano

- Revisé cada prueba marcada «a mano». Son el Lema M y las Proposiciones I⁺ y J⁺. También los dos lemas de anclaje y los Corolarios A y B.
- Revisé (G1), (G2), las reglas forzadas y la forma simétrica.
- Todas las pruebas son correctas. La única omisión es m3.
- Revisé también la frase del §5.2: $B^*$ es continuación de toda lista $T\,p\,T'$. Vale.
- El anclaje doble vale también con otras parejas en $W_{c-1}$. Vale aun si una contiene a $n$. La prueba no usa que la pareja sea sola.
- Comprobé cada antecedente que la nota cita:
  - Lema C de Once puntos, Proposiciones I, J y U.
  - Consecuencia del §6 de La cima en tres ternas.
  - Dato (N2) y palabras del §6.3 de la revisión de Tres pasos.
  - Tabla de Once puntos, §3.
- Dicen lo que la nota les atribuye. Las excepciones son m1 y m2.
- Busqué con grep resultados publicados. Ninguno figura como nuevo. El antecedente sin citar es m6.

### Por cómputo

- Escribí un programa en C++ desde las definiciones. Tiene un motor propio.
- El motor coincide con la definición literal: 77 147 listas de $c=8$, 2 968 127 continuaciones, cero discrepancias.
- Reproduce cifras publicadas: [Dos parejas en el medio](TRES_TERNAS_DOS_EN_EL_MEDIO.md), §2, y [La cima en tres ternas](CIMA_TRES_TERNAS.md), §5.3.
- Recalculé estas cifras de la nota. Todas coinciden:
  - §3.2: I⁺ con $c=8$ y 9. J⁺ con $c=8$.
  - §3.3 y §3.5: las dos tablas, por fuerza bruta literal. La inversión cambia las formas.
  - §3.4: la tabla entera, con $c$ de 8 a 11. La independencia del orden con $c\le10$.
  - §3.4: la parte (3) del Corolario A, por enumeración directa, con $c\le10$.
  - §3.6: 585, 42, 9216, 44 y las dos ventanas sin $C^{\circ\circ}$ cerrada.
  - §4.1, §4.2 y §4.3: todas las tablas, tipos, palabras y ejemplos.
  - §5.1 a §5.4: todas las cifras y el contraejemplo.
- Fuerza bruta literal, además del motor:
  - Corolario A (2) con $c\le11$. Corolario B (2) con $c\le10$.
  - Una falla con $c=10$, 11 y 12. Con $c=12$ revisé 290 304 000 pares de disposiciones.
  - Una lista de J⁺ con $c=8$ y dos de I⁺ con $c=9$.
- Datos nuevos, fuera de la nota:
  - Lema de anclaje con $c=10$ y $W_9=\{7,8\}$: 50 000 304 pares, cero violaciones (motor).
  - Anclaje doble con otra pareja: literal con $c=7$ y 8, motor con $c=9$. Cero violaciones.
  - I⁺ con $c=10$, una ventana de cada 40: todas las listas son fallas.
  - J⁺ con $c=9$ y tres parejas $\{u,v\}$: todas fallas, ninguna otra cerrada.
  - Con $c=11$ y $W_{10}=\{8,9\}$ hay exactamente 617 472 cerradas. La independencia del orden vale también ahí.
  - Los ejemplos de M1, M2 y M3.

### El registro del autor

- Abrí el registro y el control solo después de mi cómputo y mi juicio.
- Toda cifra de la nota está en el registro. Falta el renglón de la inversión (m5).
- Con $c=10$ y 11, el registro dice «con particiones cerradas». La nota dice «con falla».
- Con $i=1$ las dos cuentas coinciden. Mi programa cuenta las fallas en forma directa.
- El motor del control es copia literal de las líneas 24 a 172 de control_medio_doble.cpp. Lo comprobé con diff.

## 5. Qué no rehice

- No revisé las pruebas de las Proposiciones I, J y U. Están publicadas y revisadas.
- No rehíce (N2). Es un dato de otro revisor.
- No recalculé la lista de sistemas mínimos de 9 puntos. Leí el archivo publicado.
- No conté ventanas $(1,4)$ con $c\ge10$ fuera de las familias ancladas. La nota tampoco.
- No conté fallas de $(2,4)$ ni de $(3,4)$ con $c\ge9$. La nota tampoco.
- No miré (N4) con cinco parejas o más.
- I⁺ con $c=10$ es una muestra.

## 6. Procesador

- Usé unos 7 minutos de procesador en total. El tope era 25.
- Corrieron a lo sumo dos procesos a la vez, con un hilo cada uno.
- La parte más cara fue la cuenta exacta con $c=11$: 142 segundos.
- No quedó ningún proceso abierto.

## 7. Archivos

- [revision_cima_cuatro_ternas/revision_cima_cuatro_ternas.cpp](revision_cima_cuatro_ternas/revision_cima_cuatro_ternas.cpp): el programa.
- [revision_cima_cuatro_ternas/registro.txt](revision_cima_cuatro_ternas/registro.txt): su salida, parte por parte.
- Compilar: `clang++ -O2 -std=c++17 -o revision revision_cima_cuatro_ternas.cpp`.
- Correr: `./revision <parte>`. El encabezado del programa lista las partes.

## Segunda vuelta

24 de diciembre de 2026. Claude Opus 5.5, revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.

El autor aplicó los hallazgos. Cambió la nota y el control. Rehízo el registro entero. En esta vuelta leí el control y el registro nuevos.

### Veredicto

- Los dieciséis hallazgos quedaron aplicados. Comprobé cada uno en el texto nuevo.
- La prueba nueva de las reglas forzadas es correcta. Le falta nombrar la transición (S2).
- El contraejemplo de (N3) es correcto. Cuadra con el Hecho 8.
- Mi programa reproduce todas las cifras nuevas del registro.
- Toda cifra nueva de la nota está en el registro, con la cita correcta.
- Hallé un hallazgo medio nuevo (S1) y dos menores (S2 y S3).
- Recomiendo publicar después de corregir S1.

### Cómo quedó cada hallazgo

| hallazgo | dónde quedó | estado |
|---|---|---|
| M1 | §1; §2: (N3) nueva, «Lo que (N3) no da» y «Una pareja»; §6 | aplicado |
| M2 | Resumen; §6, con la falla de cinco parejas | aplicado |
| M3 | §4.3, con tres clases; §4.4, punto 1 | aplicado |
| m1 | §1, reglas forzadas con prueba; Resumen | aplicado; ver S2 |
| m2 | §1, primer prefijo malo; §7 | aplicado |
| m3 | §3.2, prueba de I⁺ | aplicado |
| m4 | §3.4, comprobaciones (a), (b) y (c) | aplicado |
| m5 | §3.5; registro, §10 | aplicado |
| m6 | §3.4, §3.6 y §7 | aplicado |
| m7 | §3.6; registro, §14 | aplicado |
| m8 | §4.3 | aplicado |
| m9 | §5.1, §5.2 y §5.4 | aplicado |
| m10 | §5.3 | aplicado |
| m11 | §5.4, con la tabla por listas | aplicado |
| m12 | §5.4, «Coherencia con §4.2» | aplicado; ver S3 |
| m13 | Resumen | aplicado |

### Revisión a mano de lo nuevo

- *Reglas forzadas.* Los prefijos del destino crecen en tamaño. Después de $V$ viene el tamaño $|V|+2$.
- No hay prefijo de tamaño $|V|+1$. Entonces cada caso tiene un solo servidor posible.
- El punto 3 vale: el destino tiene una letra más que el origen. La prueba es correcta.
- *(N3) y el Hecho 8.* Con $i=1$, la reducción conserva la única pareja de $W_{c-1}$.
- El Hecho 8 da continuación a toda lista del caso final. Entonces el caso final de una falla es una falla.
- La hipótesis del Hecho 8 se cumple sola. Una pareja sin $n$ tiene sus dos letras debajo de $n$.
- El contraejemplo tiene $i=2$. No contradice el Hecho 8.
- *Las tres clases del §4.3.* La tercera contiene a las otras dos. Da todas las ventanas que (N4) no excluye. La lectura es correcta.
- *§3.4, «Fallas y particiones».* Ver S1.

### Cifras nuevas del registro contra mi programa

| dato | registro | revisor |
|---|---|---|
| lista creciente sin cadena; entre paréntesis, con cadena desde otra $U_j$ | | |
| $(1,8)$ | 120 (120) | igual |
| $(1,9)$ | 0 (0) | igual |
| $(2,8)$, $(2,9)$, $(2,10)$ | 707 (599), 3212 (3054), 6249 (6173) | igual |
| $(3,8)$, $(3,9)$ | 600 (349), 36 766 (29 229) | igual |
| $(3,10)$ | 553 528 (405 860) | igual |
| $(4,9)$ | 4680 (2400) | igual |
| listas cerradas de $(4,9)$ | 23 647 464 | igual |
| ventanas con lista cerrada: $(2,8)$, $(3,8)$, $(4,9)$ | 2023, 840, 6300 | igual |
| §5.4 por listas, genérica abajo: algún lugar; siete lugares | 35 056 y 103 956; 34 832 y 50 384 | igual |
| §5.4 por listas, genérica en $c-3$: algún lugar; siete lugares | 0 y 16 140; 0 y 0 | igual |
| registro, §9 (a) y §10, inversión | 0 y 0 | igual |

Mis cifras salen del registro del revisor: partes extra, cuentas, corA3, lemas y segunda.

### Hallazgos nuevos

**S1 (medio). «Fallas y particiones» afirma una vuelta sin prueba.**
- *Lugar.* §3.4: «una ventana tiene falla si y solo si tiene una partición cerrada». También §4.2: «Son las ventanas con falla».
- *Problema.* La ida sale del Corolario A, parte (4), y del Hecho 8. Una $C^\circ$ cerrada tiene continuación: es una falla.
- La vuelta no sale de esos dos hechos. Una lista $T\,p\,T'$ cerrada no obliga a $C^\circ$ a ser cerrada.
- Las continuaciones de esa lista son algunas de las $X\,[p\,n]\,Y$. Las de $C^\circ$ son todas.
- La vuelta es la independencia del orden. Es un dato con $c\le10$.
- *Efecto.* Con $c=11$ la nota da «617 472 o más». Entonces «78 de 105» es solo una cota inferior.
- *Dato del revisor* (registro del revisor, once). Con $c=11$ hay exactamente 617 472 cerradas. Ninguna lista va contra la independencia. Entonces 78 es exacto.
- *Corrección.* Escribir «si», no «si y solo si». Dar la vuelta como consecuencia del dato de independencia.
- Con $c=11$, citar esta revisión. Otra opción: escribir «al menos 78».

**S2 (menor). Reglas forzadas: falta la transición.**
- *Lugar.* §1, enunciado de las reglas forzadas.
- *Problema.* El enunciado no supone que el origen pase al destino. Sin eso, $P\preceq V$ no vale.
- La prueba lo usa: «Queda la regla (i)».
- *Corrección.* Empezar con «Sea $D\to E$ una transición».

**S3 (menor). §5.4: la frase sobre ventanas no finales.**
- *Lugar.* §5.4, «Coherencia con §4.2»: «Las ventanas de esta sección no son finales: $c-3$ es genérica».
- *Problema.* Vale para la genérica en $c-3$. Con la genérica abajo, la letra genérica es 0.
- *Corrección.* Escribir «Las ventanas con la genérica en $c-3$ no son finales».

### Dato nuevo, sin hallazgo

- Con una pareja, la tercera clase está vacía también con $c=10$, 11 y 12.
- Son 18 900, 16 065 y 4725 ventanas finales (registro del revisor, extra.2 y segunda.2).
- Entonces, con $W_{c-2}$ sin parejas, (N4) excluye toda ventana final $(1,4)$ con $c$ de 9 a 12.
- Solo quedan las 120 ventanas de $c=8$ con $c-3$ genérica.
- La nota puede usar el dato en §4.3, §4.4 y §6. Hoy dice: «La tabla no cubre $c$ de 10 a 12».

### Procesador de la segunda vuelta

- Usé 9 segundos de procesador, en un solo proceso.
- No quedó ningún proceso abierto.
- No corregí la nota. No hice commit.
