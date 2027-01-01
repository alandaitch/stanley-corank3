# Revisión de «El caso cruzado de la cima en tres ternas»

*23 de diciembre de 2026. Claude Opus 5.6 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [CASO_CRUZADO_TRES_TERNAS.md](CASO_CRUZADO_TRES_TERNAS.md). Escribí mi programa desde el texto. Abrí el control y el registro del autor al final, con una excepción que digo en el §5.

## 1. Veredicto

- No hallé errores graves. No hallé contraejemplos.
- Las pruebas a mano cierran: la Proposición I, la herencia, las reducciones, la Proposición B y la Consecuencia V.
- Rehíce todas las bases por cómputo. Todas coinciden.
- Rehíce la base del Lema C sin (F6), completa, hasta $c=12$.
- Hay un hallazgo medio, de antecedentes. Hay ocho menores.
- La nota puede entrar al repositorio con esas correcciones.

La nota no prueba la conjetura de Stanley. No descarta el caso cruzado.

## 2. Hallazgos

**H1 (medio). Antecedentes sin citar.**

- *Lugar.* Resumen, §1 (Herencia), §4.1 y §5.1.
- *Qué pasa, primero.* La Proposición B dice «$W_{c-2}$ tiene alguna pareja». Ya es la Consecuencia 10 de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §6. [La cima en tres ternas](CIMA_TRES_TERNAS.md), §6, la aplica a este mismo caso.
- *Segundo.* La herencia es la Proposición R de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §2. Sus partes son el Hecho 3 y el Lema D de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6. Esas notas la dicen con dos parejas en $W_c$.
- *Tercero.* Los casos 2 y 3 del Lema C tienen la forma del Teorema M de [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md), §4. La nota cita ahí solo la excepción.
- *Corrección.* Citar los tres. Decir que lo nuevo de la Proposición B es la familia 6.

**H2 (menor). Estados viejos en «De qué depende».**

- *Lugar.* §8.
- *Qué pasa.* La Proposición U figura «a mano». Tiene revisión por IA: [revisión de Once puntos](REVISION_ONCE_PUNTOS_POR_CAPAS.md), octava ronda.
- La forma simétrica también la tiene: [revisión de La cima](REVISION_CIMA_TRES_TERNAS.md), «Complementos (§1)».
- *Corrección.* Poner «a mano, con revisión por IA» en las dos.

**H3 (menor). Falta decir de qué dependen los resultados finales.**

- *Lugar.* §8.
- *Qué pasa.* La tabla no tiene renglón para la Proposición B ni para la Consecuencia V. No nombra la definición de primer prefijo malo.
- *Corrección.* Agregar los tres renglones.

**H4 (menor). «Irreducible» no está definida.**

- *Lugar.* §5.1, control redundante.
- *Qué pasa.* La nota define «genérica» con $z\le c-3$. Con esa definición, las listas son 5130 y 13 158. La nota da 10 260 y 26 316: el doble.
- *Causa.* El control admite además una letra $c-3$ suelta en las tres palabras. Es la definición de [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §3.
- *Corrección.* Definir «irreducible» o dar las cifras 5130 y 13 158. Ninguna prueba usa este control.

**H5 (menor). La tabla de la base del Lema C.**

- *Lugar.* §4.1.
- *Qué pasa.* «Ventana» es un par de palabras en el §2. En la tabla es una terna de palabras. «Pares $(D,W_{c-2})$» no es la cantidad de casos: cada par va con varias ventanas.
- *Corrección.* Decir «ternas de palabras». Agregar los casos $(D,\text{ventana})$, que da el §4 de este informe.

**H6 (menor). Una hipótesis usada y no dicha.**

- *Lugar.* §5.1, Proposición B, primer punto.
- *Qué pasa.* El Teorema T′ pide $c\ge6$. La prueba no lo dice.
- *Corrección.* Agregar: «Vale $c\ge6$, porque $W_c$ tiene tres parejas».

**H7 (menor). Lema A con dos parejas.**

- *Lugar.* §5.1, último párrafo de la prueba.
- *Qué pasa.* «El mismo argumento» es correcto, pero saltea un paso. Se parte una de las dos parejas y se quitan las genéricas. Queda una cerrada con una pareja: una de las 1152. La segunda pareja sale de los tres modos. El rango es $c\le13$.
- *Corrección.* Escribir ese paso y ese rango.

**H8 (menor). Fallas previas de tres pasos con tres parejas.**

- *Lugar.* §4.2 y §7.
- *Qué pasa.* La [revisión de Tres pasos con una pareja abajo](REVISION_TRES_PASOS_UNA_PAREJA.md) ya halló $D$ sin cadena con tres parejas en $W_c$. Son 308 unidades con $c=6$. Su ejemplo tiene dos parejas en $W_{c-1}$: no es el caso cruzado. La nota [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §6 (d), da además listas ordenadas sin cadena.
- *Corrección.* Citar los dos datos como contexto. No hay contradicción.

**H9 (menor). Nombres y estado.**

- «Lema C» es también un lema de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §5, nota que esta cita. Conviene un aviso, como el de la Proposición U.
- El Alcance dice «Ningún revisor las repitió». El §4.1 dice «hasta $c=9$» para el recorrido sin (F6). Hay que actualizar los dos, y el §10.
- [CONTINUAR_22.md](CONTINUAR_22.md) presenta el caso cruzado como exploración sin revisión. Hay que enlazar la nota.

## 3. Qué rehice a mano

**Proposición I.** Vale para todo $c\ge6$.

- *Paso 1.* Los prefijos de $C$ con a lo sumo $c-3$ letras no tienen a $p$. La regla (ii) pide $V\cup\{p\}\preceq C_{h+1}$. Falla en el umbral $p$.
- *Paso 2.* La forma de complementos es la del puente, §3. Los tamaños cierran: $R$ y $S$ tienen $c-1-k$ letras. Las compañeras de $p$, $n$ y $g$ son $w$, $x$ e $y$. Entonces una pareja aporta una sola letra de $\{p,n,g\}$.
- *Bajada en $k$.* El caso $k<c-3$ usa solo los prefijos ya obtenidos.
- Las dos palabras son compatibles y las tres parejas son cruzadas. La proposición da entonces casos del caso cruzado.

**Herencia y familias.** La herencia sale del Lema H y de sus prefijos. Las tres formas del §2 salen de la tabla. (F6), (F9) y (F10) valen para cada partida. Son necesarias, como dice la nota.

**Lema C.**

- Una cadena desde $D^*$ da una desde $D$. La partida con $z_0$ afuera existe siempre. También si $a_1$ y $b_1$ comparten bloque en $D$.
- Toda letra $z\le c-4$ fuera de $K$ es suelta en $D^*$ y en las tres palabras. Pesa menos que $m$, $n$ y $g$. El Corolario del Lema H la repone.
- La cota es $c-3\le|K|$. Da 9, 11 y 12.
- El lema no pide que $W_{c-3}$ sea compatible con las otras. La prueba no lo usa.

**Los tres modos del Lema A.** Son todos. Partir $[a\,b]$ no cambia el estado de otra letra. Quedan cero, una o dos genéricas entre $a$ y $b$. Son los tres modos, en ese orden. El rango de peso de una letra insertada puede ser cualquiera hasta $c-3$.

**Proposición B.**

- El Teorema T′, la Proposición U y la Proposición U′ dicen lo que se usa. Leí los tres enunciados en sus notas.
- Con una pareja en la familia 10, $S$ tiene letras menores que $p_0$. Entonces $p$ y $q$ están en la tercera parte de $L_S$, que es creciente. Las seis letras van antes. Contradice (F10).

**Consecuencia V.** Los tres puntos salen de la Proposición B y del Lema C. El prefijo $0,\dots,c-3$ es propio: es bueno.

## 4. Qué rehice por cómputo

Programa: [revisor.cpp](revision_caso_cruzado_tres_ternas/revisor.cpp). Registro: [registro.txt](revision_caso_cruzado_tres_ternas/registro.txt).

El programa tiene una función literal de «servir», sin tablas. La búsqueda rápida es otra función. Las comparé en todos los casos cruzados compatibles con $c\le8$.

**Ventanas finales.** Son 1572, con 9 982 656 listas. En 20 hay cerradas: 72, 8, 576 y 1152, o sea 1808. El patrón coincide lista por lista en las 1572. No hay discrepancias.

**«No hay cadena», por fuerza bruta literal.**

| $c$ | Casos, todos | Cerradas | Sin parejas, una, dos | Discrepancias |
|---|---|---|---|---|
| 6 | 792 | 92 | 80, 12, 0 | 0 |
| 7 | 80 784 | 1620 | 1312, 308, 0 | 0 |
| 8 | 4 677 696 | 21 800 | 16 800, 4976, 24 | 0 |

Con $c=9$ y 10 usé muestras de la familia 6. Son 30 y 10 cerradas, y otras tantas abiertas. No hay discrepancias.

**Proposición I.** Con $c=6$ a 9 son 72, 1152, 14 400 y 172 800 listas. Todas son cerradas.

**Base del Lema C, completa y sin (F6).** Cada caso se decide buscando $C$, $B$ y $E$. No uso el patrón del §2.

| $c$ | Parejas | Ternas de palabras | Pares $(D,W_{c-2})$ | Casos $(D,\text{ventana})$ | Sin cadena |
|---|---|---|---|---|---|
| 6 | 1 | 8 | 30 | 48 | 0 |
| 7 | 1 | 88 | 240 | 2112 | 0 |
| 8 | 1 | 200 | 1800 | 24 000 | 0 |
| 9 | 1 | 120 | 10 800 | 86 400 | 0 |
| 8 | 2 | 360 | 4676 | 40 488 | 0 |
| 9 | 2 | 2217 | 70 680 | 1 498 824 | 0 |
| 10 | 2 | 4457 | 997 104 | 21 116 376 | 0 |
| 11 | 2 | 3608 | 9 362 112 | 136 638 336 | 0 |
| 12 | 2 | 1008 | 23 412 960 | 341 671 680 | 0 |

Entonces la base del Lema C no necesita la base del §2.

**Lema A.**

- *Familia 9.* Los tres modos dan 194 688 casos compatibles. Ninguno es cerrado.
- *Familia 10, una pareja.* Dan 554 112 casos compatibles. La herencia descarta 2304. Busqué los otros 551 808. Son cerrados 1152, todos con $c=11$ y $W_{10}=\{6,7\}$. La pareja es $\{0,8\}$, $\{1,8\}$, $\{2,8\}$ o $\{3,8\}$: 384, 384, 288 y 96.
- *Familia 10, dos parejas.* Son 654 912 casos compatibles. La herencia los descarta a todos. En una muestra de 2048, buscada sin herencia, tampoco hay cerradas.
- *Sin los tres modos.* Recorrí toda $C$ con una pareja y sin genéricas, con $c\le10$. Son 1 503 360 en la familia 9 y 725 760 en la 10. Ninguna es cerrada.

**Tres pasos en la familia 6, completo hasta $c=10$.** Con una o dos parejas en $W_{c-2}$ no hay excepciones. Con tres parejas y $c=10$ hay 600, en 86 cuaternas de palabras. Tienen la forma que dice la nota.

**Los sistemas.** Son 15 970 sistemas de 11 puntos. En todos se alcanza una excepción y también otra $D$. Ninguno es malo.

**Ejemplos escritos, por fuerza bruta literal.** Coinciden los del §3, del §4.2 y del §7. En el del §4.2, $D$ tiene dos continuaciones. Tienen 8064 y 6720 continuaciones, y ninguna sigue.

## 5. Comparación con el registro del autor

- Coinciden las cifras de todas las partes, salvo la parte 5. H4 explica la diferencia: es de definición.
- En la parte 7, el autor cuenta los casos con continuación. Mis casos menos los que no tienen continuación dan sus cifras. Con $c=10$ son 505 641 176 y 121 750 288, con dos y tres parejas.
- *Orden de lectura.* Abrí el registro y parte del control con mi última corrida en marcha. Era la de insertar dos letras en la familia 10. El programa ya no cambió para esa corrida.
- No corrí el control del autor. No lo leí entero.

## 6. Qué no cubrí

- Las bases del Teorema T′ y de S₃′. Leí sus enunciados y el estado de su revisión.
- La fuerza bruta literal completa con $c\ge9$. Ahí hay solo muestras y ejemplos.
- La lista de 11 puntos de Once puntos, citada en el §6 como contexto.
- Los antecedentes los busqué por palabras. No leí enteras todas las notas de la carpeta.
- El autor y el revisor son modelos de la misma empresa. Sus errores pueden coincidir.

*Alcance de la nota.* Es correcto. Dice el modelo. Dice que no descarta el caso cruzado ni la cima en tres ternas. Dice que no prueba la cima llena, la conjetura de Stanley ni la Conjetura A. Separa la Proposición U de la Hipótesis U.
