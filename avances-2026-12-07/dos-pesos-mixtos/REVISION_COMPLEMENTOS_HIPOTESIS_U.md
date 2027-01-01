# Revisión de «Complementos de la Hipótesis U»

23 de diciembre de 2026. Claude Opus 5.5 (Anthropic), revisor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.

*Qué reviso.* La nota [Complementos de la Hipótesis U](COMPLEMENTOS_HIPOTESIS_U.md), del 23 de diciembre de 2026. No está publicada. Cierra por escrito los seis hallazgos de la auditoría de la Hipótesis U.

*Independencia.* Leí la nota y las notas que cita. Escribí mi programa desde las definiciones de las notas. Abrí el registro del autor al terminar mi juicio y mi cómputo. No abrí su programa.

*Nombres.* Uso los órdenes de la nota: décima a decimoséptima. «El esqueleto» es la nota CRITERIO_DEL_ESQUELETO. Cito las demás notas por su archivo.

## 1. Veredicto

- Las pruebas nuevas son correctas. Las rehice a mano, renglón por renglón.
- No hay hallazgos graves ni medios. Hay ocho hallazgos menores.
- Ningún hallazgo toca un enunciado ni una prueba. Tocan citas, tablas y la descripción del cómputo.
- La nota no dice que U quede probada. Lo dice en «Alcance», en §8 y en §9.
- Mi programa reproduce todas las cifras de §7. Ninguna comprobación falla.
- Propongo publicarla con las ocho correcciones de §4.

## 2. Revisión a mano

| Pieza | Lugar | Juicio |
|---|---|---|
| Lema de la palabra de rangos | §1 | Correcto. (1) junta el Principio de borde y el Corolario 1 de la décima, §2. (2) sale de la definición de reducción. (3) sale de (1) y (2). |
| Lugares de la inversa; (S1), (S2) y (S3) | §2 | Correctos. Rehice las cuatro fórmulas de (S3), con los dos casos de cada punta. |
| Proposición de la forma inversa | §2 | Correcta. Rehice (G1) a (G4) y (c1) a (c4). Rehice «seguidos», la tabla de tipos, los cortes y la biyección. |
| Clases de inversión | §2 | Correctas: 1, 4, 8 y 4 clases. Las formas 1 a 7 pasan a 2, 1, 4, 3, 6, 5 y 7. |
| Corolario R, tercera parte | §3 | Correcto en sus cinco renglones. No hay círculo: (1) y (5) salen de la definición de la inversa. |
| Lema de la cuenta K1 | §4 | Correcto en las dos direcciones. Los lugares viejos usan los mismos conjuntos. El lugar nuevo da (K1-I) o (K1-II). |
| Corolario de la cuenta K1; (R3) | §4 | Correctos. $\mathbf 1_{u'}\le\mathbf 1_x$ equivale a: el rango de $u'$ es mayor o igual que el de $x$. |
| Igualdad de (K1-I) y (K1-II) | §7, Parte B | Correcta. La inversión lleva el lugar $p-1$ de $S'$ a $p^R-1$. Cambia I por II. |

*Puntos finos que miré.*

- Puntas con $h_2=h_1+2$. No pueden valer a la vez $b_1=h_1+1$ y $a_2=h_2-2$. Las dos parejas de $S$ se cruzarían. Vale $b_1\le a_2$.
- Corte KP con la pareja en $h$. El lugar $h+2$ de $Y^*$ es de una letra suelta. Con $h_2=h_1+2$ el hueco sería AI, no KP.
- (c4). Sus dos igualdades son hipótesis. En (c1) y (c2) son consecuencias. La prueba trata bien los dos casos.

## 3. Citas y tablas

*Qué miré.* Todas las citas de §1 a §4. Filas de §5 y §6, por muestreo.

- §1. Cada fila de la tabla de piezas coincide con la decimoséptima, §1 y §2. La cota $c'\le 17$, con tres genéricas, es su Paso 9.
- §2, «Dónde se usa». El Teorema L, caso B, y el Teorema D, «Reducción», usan la inversión de esquemas. Los dos llevan $\{a,b\}$ al segundo hueco.
- §2, «Una continuación con dos esquemas». La decimotercera, §7, prefiere (c1) a (c2). La nota lo dice bien.
- §3, «Dónde se usa». Son seis citas: Lema L′, Teorema L, Lema M′, Teorema D, U₁ y RW. Cada una dice lo atribuido.
- §4. La cuenta K1 completa de la decimoquinta, §5, es el lema con los dos órdenes. La cuenta «Centro K1» de la decimotercera, §8, es el corolario.
- §5.1. Miré las filas del Corolario R.
- §5.2. Miré el Teorema D paso por paso y los Lemas M y M′. Miré también el Teorema L y «Lo que no usa».
- §5.3 y §5.4. Miré el Teorema U₀, «Un candidato…» y la Proposición RW.
- §6. Filas miradas: Especial, Forma, Hecho 3, D, K, P, R, S, U y §6.4.

*La observación sobre el Lema C es correcta.* La decimosexta, §6, dice que el Teorema L usa el Lema C. Su prueba usa solo el Lema C′, en el paso (A4).

## 4. Hallazgos

### Graves

Ninguno.

### Medios

Ninguno.

### Menores

**M1. El Paso 5 del Teorema D.**

- *Lugar.* §4, «El Teorema D», renglón del Paso 5.
- *Problema.* La nota dice que el Paso 5 es (K1-II). El Paso 5 de la decimosexta tiene dos casos. Si $z'$ tiene rango 0, la cuenta da $L(Y^*_{p-1})\le L(A)+\mathbf 1_0$. Es (K1-I): la decimosexta dice «Como en el Paso 3». Si $z'$ pesa más que $y'$, la cuenta es (K1-II).
- *Corrección.* Escribir: «Paso 5: (K1-I) si $z'$ tiene rango 0; (K1-II) si $z'$ pesa más que $y'$». La conclusión no cambia. El Teorema D usa solo la dirección «si», con $u'$ de rango 0.

**M2. La cita de la decimocuarta, §7.**

- *Lugar.* §4, «Sin prueba escrita».
- *Problema.* La nota dice que la decimocuarta, §7, menciona «Hueco KP» y «Esquema AI.W.AII». Esa sección menciona las cuentas del hueco KP y del centro K1. No menciona AI.W.AII.
- *Corrección.* Escribir: «La decimocuarta, §7, menciona la del hueco KP, junto a la del centro K1».

**M3. El Teorema U₀ es asistido.**

- *Lugar.* §1, «Tipo»; §5.4, columna «Tipo».
- *Problema.* Los dos lugares nombran como asistidos al Teorema del esqueleto, a L1 y a L2. Omiten el Teorema U₀. La decimoséptima, §1, dice que U₀ es asistido por cómputo. Lo usan el Paso 7 y la pieza 2 de §1.
- *Corrección.* Agregar el Teorema U₀ a los asistidos, en los dos lugares.

**M4. Dos filas de §5 con citas inexactas.**

- *Lugar.* §5.2, fila «Lema M»; §5.3, fila «Un candidato define una estructura válida».
- *Problema.* §5 promete las citas directas de cada prueba. La prueba del Lema M no usa la desigualdad (2). La usan la prueba de (R1) y el Lema A⁺. La cuenta «Un candidato…» de la undécima, §8, termina con el Corolario N. La fila dice solo «cuentas directas».
- *Corrección.* Quitar «desigualdad (2)» de la fila del Lema M. Agregar «Corolario N» a la otra fila.

**M5. La fila «Especial».**

- *Lugar.* §6.1, fila «Especial».
- *Problema.* La fila dice: en el paso $C\to B$, $u$, $v$, $x$ e $y$ son letras de más. La decimoséptima, §1, «Una precaución», agrega: «salvo que una sea $p$».
- *Corrección.* Agregar esa excepción a la fila.

**M6. La fila K.**

- *Lugar.* §6.2, fila K, columna «Otros enunciados con ese nombre».
- *Problema.* La columna dice «—». La carpeta tiene la Proposición K de DOS_PASOS_PAREJA_ALTA, §4. Tiene también el Corolario K de DOS_NUCLEOS.
- *Corrección.* Nombrar los dos enunciados en esa columna.

**M7. El choque de (S1) a (S3).**

- *Lugar.* §6.4.
- *Problema.* La nota dice que buscó choques. Nombra solo «K1». (S1) a (S3) chocan con las condiciones (S1) a (S5) de TRES_PASOS_TIPO_L. Chocan también con (S1) a (S6) de TEOREMA_R_SAT. Las dos notas están en la misma carpeta.
- *Corrección.* Nombrar el choque en §6.4. Otra opción: renombrar (S1) a (S3), por ejemplo (Inv1) a (Inv3).

**M8. Las unidades del cómputo.**

- *Lugar.* §7, Parte A, «Qué recorre»; Partes B y C, «Resultado».
- *Problema.* «Qué modo sirve a cada lugar» sugiere un solo modo por lugar. La cifra 477 227 cuenta conjuntos de modos: I, II o los dos. Con un solo modo por lugar, mi programa da 80 490 datos. Los «91 290 casos» del corolario son pares de forma y letra. Los casos distintos de origen, destino, pareja y orden son 76 760. Las «918 612 tuplas» son las parejas con $k\le 3$.
- *Corrección.* Escribir «qué modos sirven a cada lugar». Nombrar la unidad de cada cifra.

### Observaciones, sin corrección pedida

- *Hecho 3.* La fila de §6.1 dice que lo citan la décima y la decimoséptima. La décima lo nombra solo en su §9. Lo usa sin nombre en §7: «uniendo parejas». El esqueleto lo cita en §1 y §2. La fila puede agregarlo.
- *La «Lectura» del lema.* Mi cómputo la respalda. Con $k=3$ fallan las dos cuentas en 3 095 432 casos. Otro destino continúa a $S'$ en 3 009 468. Ninguno, en 85 964.
- *La hipótesis «$Y$ continúa a $S$».* Hace falta. Sin ella, con $k=2$, vale una cuenta en 2 232 818 casos. En todos, esa $Y$ no continúa a $S'$.

## 5. Cómputo propio

*Programa.* [revision_complementos.cpp](revision_complementos_hipotesis_u/revision_complementos.cpp), en C++17, sin bibliotecas externas. Lo escribí desde las definiciones de la undécima a la decimosexta. No usa programas de las notas ni del autor.

*Cómo decide «tiene continuación».* De dos maneras. Una: búsqueda con memoria sobre los bloques del destino. Otra: recorrido de todos los destinos, con las reglas (i) y (ii). La orden `pares` compara las dos en cada origen.

| Orden | Recorre | Comprueba |
|---|---|---|
| `ternas` | las 26 ternas | lista de la decimotercera, parejas por esquema, clases, formas 1 a 7, representantes |
| `abstracto 10` | datos abstractos con $3\le N\le 10$ | dato invertido válido, (S3), imagen de las formas, (G4), tipos, esquema inverso, juntas, lista |
| `palabras 4` | toda palabra de rangos con $k\le 4$ | Corolario R con su tercera parte, tuplas en los dos órdenes, hecho simple, caso mínimo |
| `pares 4 200` | todo par $(S,Y)$ con $k\le 3$; con $k=4$, una muestra | (S1) lugar por lugar, continuación, puntas, formas, esquemas y cortes. También: cuenta K1, corolario, (R3), «partible con la misma $Y$» |

*La muestra con $k=4$.* Entra $w$ si una mezcla fija de $\min(w,w^R)$ es divisible por 200. La muestra es cerrada bajo inversión. Tiene 47 416 palabras y 123 232 200 pares.

*Controles negativos.*

- Una imagen equivocada, con (c1) fijo, falla en 56 010 datos abstractos.
- Sin «$Y$ continúa a $S$», las cuentas K1 no alcanzan: ver las observaciones de §4.

*Las cifras de §7.*

| Cifra | Nota | Este programa |
|---|---|---|
| Parte A: datos, formas, datos con forma | 477 227; 357 540; 196 895 | iguales |
| Parte A: esquemas; con toda pareja en junta | 26; 26 | iguales |
| Ternas con 0 a 3 parejas; clases | 1, 7, 13, 5; 1, 4, 8, 4 | iguales |
| Parte B, $k=0,1,2$: pares, con continuación, formas | tabla de §7 | iguales |
| Cuenta K1: casos, misma $Y$, (K1-I), (K1-II) | 938 608; 912 070; 605 946; 605 946 | iguales |
| Corolario de la cuenta K1 | 91 290 | 91 290 pares de forma y letra |
| Parte C, tabla por $k$ | tabla de §7 | iguales |
| $k=4$, con continuación, por parejas | 936 176; 3 553 492; 3 687 796; 1 179 000; 56 400 | iguales |
| Parejas miradas; casos mínimos | 15 628 212; 616 | iguales |
| Dos parejas o más, con continuación, sin partible | ninguno | ninguno |

*Más allá de §7.*

- Parte B completa con $k=3$: 344 428 800 pares; 75 029 450 con continuación; 96 467 716 formas.
- Cuenta K1 con $k=3$: 86 037 388 casos. La búsqueda directa coincide con las cuentas en todos.
- (K1-I) y (K1-II) valen en 53 722 649 casos cada una, con $k=3$.
- (R3), comprobado directo: 15 268 formas K1 de orígenes sin parejas partibles.
- En total: 472 000 752 pares $(S,Y)$ y 119 276 064 casos de la cuenta K1. Ninguna falla.

*Una corrida previa.* La primera versión tomaba una palabra de cada 200, en el orden del generador. Esa muestra no es cerrada bajo inversión. Falló una sola comprobación: la simetría de la suma de esquemas. Es un defecto de mi muestra, no de la nota. Las comprobaciones par por par no fallaron. El registro cuenta esa corrida.

*Comparación con el registro del autor.* Lo abrí al terminar. Todas sus cifras coinciden con las mías. Coincide la Parte A, por $N$. Coincide la Parte B, por $k$. Coincide la Parte C, por $k$ y por parejas. Su «(R3) en formas K1» es mi cuenta de pares de forma y letra.

## 6. Qué rehice y qué no

*Rehice.*

- A mano: todas las pruebas nuevas de §1 a §4.
- A mano: todas las citas de §1 a §4. Filas de §5 y §6, por muestreo.
- Por cómputo: las Partes A y C completas. La Parte B completa con $k\le 3$. Con $k=4$, una muestra.

*No rehice.*

- El Lema de la palabra de rangos con pesos literales. Mi programa trabaja por rangos.
- La Parte B completa con $k=4$. Pide horas de procesador.
- Las pruebas de los resultados citados. Miré solo que cada cita diga lo atribuido.
- Todas las filas de §5 y §6. Las miré por muestreo.
- El programa del autor. No lo abrí.

## 7. Procesador

- Total: unos 310 s, unos 5 minutos. El tope era de 25 minutos.
- Corridas finales: 104 s. Corridas previas: 184 s.
- Cuatro compilaciones y controles breves: unos 20 s.
- Corrieron a lo sumo dos procesos a la vez. Ningún proceso quedó abierto.

## 8. Archivos

- [revision_complementos.cpp](revision_complementos_hipotesis_u/revision_complementos.cpp): el programa.
- [registro.txt](revision_complementos_hipotesis_u/registro.txt): su salida.
- Compilar: `c++ -O2 -std=c++17 -o revision_complementos revision_complementos.cpp`.
- Correr: `./revision_complementos ternas`, `abstracto 10`, `palabras 4` y `pares 4 200`.
