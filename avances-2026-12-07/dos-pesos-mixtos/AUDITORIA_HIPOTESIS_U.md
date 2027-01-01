# Auditoría de la cadena que da la Hipótesis U con K = 4

*23 de diciembre de 2026. Claude Opus 5.5 (Anthropic), auditor independiente, a pedido de Alan Daitch. Ningún humano revisó este texto.*

Notas auditadas, en orden: [PASO_POR_CLASES.md](PASO_POR_CLASES.md) (décima), [FORMA_NORMAL.md](FORMA_NORMAL.md) (undécima), [UNA_PAREJA.md](UNA_PAREJA.md) (duodécima), [VARIAS_PAREJAS.md](VARIAS_PAREJAS.md) (decimotercera), [PAREJA_LIVIANA.md](PAREJA_LIVIANA.md) (decimocuarta), [CONTINUACION_CANONICA.md](CONTINUACION_CANONICA.md) (decimoquinta) y [DOS_PAREJAS.md](DOS_PAREJAS.md) (decimosexta). Programas y registros del auditor: [auditoria_hipotesis_u](auditoria_hipotesis_u/).

## 1. Veredicto

- No hallé huecos en las juntas entre notas. Ningún hallazgo es grave. Ninguno es medio.
- Cada resultado citado dice lo que la prueba que lo cita necesita. Revisé hipótesis, rangos de índices y posición de $\{a,b\}$.
- No hay circularidad.
- La parte a mano termina en el Corolario D1: ningún caso mínimo tiene dos parejas o más.
- El Corolario D2 agrega los Teoremas U₀ y U₁. Los dos son asistidos por cómputo. Con siete letras de más o más, D2 depende de esos programas.
- Mi cómputo propio, de punta a punta, da 616 casos mínimos con $k\le 6$. Todos tienen $k\le 4$ y a lo sumo una pareja.
- No digo que U esté probada. Digo esto: a mi vista, la cadena no tiene huecos en sus juntas. U depende de las siete notas, de sus revisiones y de los programas de U₀ y U₁.

## 2. Qué hice

- *Leído.* Las siete notas completas. Las tablas de hallazgos de tres informes de revisión. Las secciones del relevo sobre el tipo L y la Hipótesis U. Las definiciones de ventana de [CRITERIO_DEL_ESQUELETO.md](CRITERIO_DEL_ESQUELETO.md), §1. El renglón de [PAREJAS_TIPO_L.md](PAREJAS_TIPO_L.md) que fija $p<h<r<r'$.
- *Rehecho a mano.* Las juntas de la §4. Además, toda la prueba del Teorema D (pasos 1 a 7), los Lemas S, Id y A⁺, los Lemas L, C, C′, M y A, la Proposición R (R1) y (R2), el Teorema L y la inversión de formas y de esquemas.
- *No rehecho a mano.* Las pruebas largas de las notas undécima y duodécima: Proposiciones N y N₁, Lemas de tope, Lema del candidato mínimo. Las tomé de sus revisiones.
- *Comprobado por cómputo.* Ver §6.

## 3. Hallazgos

Todos son menores. Ninguno cambia un enunciado.

1. **Menor. El uso de U en la décima nota, §7, está comprimido.** *Lugar:* [PASO_POR_CLASES.md](PASO_POR_CLASES.md), §7, «Para qué sirve U». *Qué falta decir.* El argumento usa cinco cosas. Una: el descenso por reducciones desde $C$ hasta un caso mínimo $C_0$. Dos: U para el paso $C\to W_{c-1}$. Tres: el Lema H en sus dos partes, insertar una letra suelta y unir dos letras vecinas. Cuatro: el Lema D. Cinco: que $C\to B$ en la ventana es el paso abstracto. Lo revisé así. $C_0$ sale de $C$ por reducciones. Las reducciones conservan el orden de las letras, salvo dentro de una pareja partida. Entonces $C'$ sale de $C_0$ insertando letras sueltas y uniendo las dos parejas de $C$. Ninguna unión da $\{p,h\}$ ni $\{r,r'\}$: la ventana lo excluye. Las letras insertadas pesan menos que $n$. *Lo que U necesita.* Las parejas del destino deben estar separadas: $a<b<e<f$. El tipo L lo da: $p<h<r<r'$ ([PAREJAS_TIPO_L.md](PAREJAS_TIPO_L.md), §1). U, tal como quedó probada, no dice nada con parejas cruzadas o anidadas. *Lo que no necesita.* La lista de las 616 palabras. *Corrección propuesta.* Escribir esas cinco piezas en §7. Citar el Lema de inserción de la decimotercera nota para la versión por clases.
2. **Menor. La inversión de esquemas no tiene prueba escrita.** *Lugar:* [VARIAS_PAREJAS.md](VARIAS_PAREJAS.md), §5, «Inversión». La usan el Teorema L, caso B, y el Teorema D, «Reducción». *Lo que comprobé a mano.* La inversa de una forma es una forma. Un tramo de modo I en $[x,y]$ pasa a un tramo de modo II en $[N-y,N-x]$. Los lugares sueltos de (G4) pasan bien: $x+1,\dots,y$ va a $N+2-y,\dots,N+1-x$. Las puntas pasan: $b_2'=N-a_1$ y $a_2'=N-b_1$. Los centros (c1) y (c2) se cambian entre sí; (c3) y (c4) quedan. Los tipos pasan así: AI a AII, KP a KP, H a H, K1 a K1. *Corrección propuesta.* Agregar esas cuentas a §5.
3. **Menor. «Partible» bajo inversión no está en el Corolario R.** *Lugar:* [DOS_PAREJAS.md](DOS_PAREJAS.md), §5, «Reducción»: «$S^R$ no tiene parejas partibles, por el Corolario R». El Corolario R ([UNA_PAREJA.md](UNA_PAREJA.md), §2) habla de continuación y de casos mínimos. Falta un renglón: $S$ con $Q$ partida, invertido, es $S^R$ con $Q$ partida en el otro orden. La prueba del Lema L′ lo dice. El Teorema L, caso B, lo usa igual. *Corrección propuesta.* Agregar ese renglón al Corolario R.
4. **Menor. La «cuenta K1» no tiene prueba en la decimotercera nota.** *Lugar:* [CONTINUACION_CANONICA.md](CONTINUACION_CANONICA.md), §5, prueba de (R3); cita [VARIAS_PAREJAS.md](VARIAS_PAREJAS.md), §8. Allí la cuenta figura como comprobada por el revisor, sin prueba. La decimoquinta da un esbozo, «La cuenta K1 completa», con un «si y solo si». *Por qué es menor.* El Teorema D usa solo la dirección «si». Los Pasos 3 y 5 la comprueban en el lugar: cambia solo el lugar $p-1$, y los demás usan los mismos conjuntos. (R2) y (R3) no están en el camino de D2. *Corrección propuesta.* Decir en la Proposición R que (R3) no tiene prueba escrita y que el Teorema D no la usa.
5. **Menor. La lista «De qué depende» del Teorema D está incompleta.** *Lugar:* [DOS_PAREJAS.md](DOS_PAREJAS.md), §6. Faltan: el Lema de la pareja interior, el Lema T, (G4), los Lemas L′, C y C′, la inversión de esquemas y el Lema A⁺ con el Lema S. Para U₀ y U₁ faltan sus lemas: Corolario N, Lema de cancelación, Lema del candidato mínimo, Proposición N₁, Lema del criterio, Lema de bajada y Lemas de tope. *Corrección propuesta.* Usar la tabla de la §5 de este informe.
6. **Menor. Cambios de nombre y homónimos.** Ninguno cambia una prueba. Pueden llevar a una cita equivocada.
   - *Especial.* En la décima nota, §3, son las ocho letras de las parejas de $B$ y de $E$. Desde la undécima, son $a$, $b$, $e$ y $f$.
   - *Genérica.* En la décima nota, §3, puede estar en una pareja de $C$. En el esqueleto y en §7, es suelta en las tres palabras.
   - *Forma.* En la undécima, «forma normal» (Proposición N). En la duodécima, «formas 0 a 7». En la decimotercera, una continuación con tramos y modos elegidos.
   - *Esquema.* En la duodécima, los números 1 a 7. En la decimotercera, una terna como KP.K1.H. La decimotercera da la correspondencia.
   - *Homónimos.* «Corolario L» (undécima, sin repetición) y «Corolario L» (decimocuarta). La prueba de D1 cita el segundo sin decir la nota. «Proposición R» (decimoquinta; también en [PAREJAS_TIPO_L.md](PAREJAS_TIPO_L.md)) y «Corolario R» (duodécima). «Proposición M» con (M1) a (M3) y «Lema M» con (M0) a (M2). «Corolario A» y «Lema A». Los pasos (A1) a (A4) del Teorema L y las condiciones (A1) y (A2) del Lema A. Los vectores $E$ y $F$ del Teorema D y $E(v)$, $F(v)$ de la undécima: coinciden donde se cruzan.
   - *Lugar.* En la décima, la cantidad de letras hasta una letra suelta. En la undécima, el índice con un orden fijo dentro de cada pareja. Coinciden en las letras sueltas.
   - *Corrección propuesta.* En cada cita, nombrar la nota.

## 4. Las juntas, una por una

### 4.1 Definiciones

| Concepto | Décima | Undécima en adelante | ¿Mismo significado? |
|---|---|---|---|
| Origen | disposición de $L$; parejas distintas de $\{a,b\}$ y $\{e,f\}$ | igual | sí |
| Destino | parejas $\{a,b\}$ y $\{e,f\}$; $g$ suelta | igual | sí |
| Continuación | literal, con pesos y orden de Gale | por clases: nueve umbrales de borde | equivalentes por el Principio de borde |
| Pide | no se usa | $m\in\partial S$, $1\le m\le N-1$ (duodécima y decimotercera) | igual en las dos |
| Modos I y II | reglas (i) y (ii) | $\mathrm{I}(m)$, $\mathrm{II}(m)$ | (i) es $\mathrm{I}$; (ii) es $\mathrm{II}$, porque $g$ no cuenta |
| Reducción | partir una pareja, en los dos órdenes, o quitar una letra suelta de más | igual en todas | sí |
| Caso mínimo | tiene continuación; ninguna reducción la tiene | igual | sí |
| Letras de más, $k$ | letras de $L$ fuera de $a,b,e,f$, sueltas o en parejas | igual | sí |
| Pareja partible | no se usa | $S$ con la pareja partida tiene continuación, en algún orden | sí: partir es una reducción |

La duodécima agrega $\mathrm{II}(0)$ e $\mathrm{I}(N)$ a los modos de las puntas. La decimotercera dice «el modo I sirve al lugar 0». Son convenciones compatibles.

### 4.2 De clases a rangos

- *Dónde está probado.* Corolario 1 de la décima (§2) y Principio de borde de la undécima (§1). (a) da «continuación con pesos implica continuación por rangos». (b) da la vuelta: se ordena cada clase en el orden de $S$. Las dos pruebas tienen revisión.
- *Letras del mismo rango.* Son intercambiables: (b) las ordena como en $S$.
- *Letra nueva.* Rango 9. No cuenta en ningún $L_t$. Coincide con «más pesada que todas».
- *Parejas excluidas.* $\{1,3\}$ y $\{5,7\}$ en todas las notas por rangos. La duodécima, §5, lo pide en las estructuras.
- *Caso mínimo por rangos.* Las reducciones de una palabra con pesos son las de su palabra de rangos. Entonces «caso mínimo» depende solo de la palabra de rangos.
- *Mismo enunciado.* La Hipótesis U del relevo: «todo caso mínimo tiene $k\le 4$», en el paso con $p<h<r<r'$. La décima la repite. D2 la da para toda palabra de rangos, dentro y fuera del régimen. Es el mismo enunciado.
- *El tope de la décima.* Su recorrido pedía a lo sumo una especial por pareja de $S$. En el régimen eso vale siempre. No cambia nada.

### 4.3 «Mínimo implica sin parejas partibles»

- Partir una pareja es una reducción en las siete notas. Quitar una letra suelta de más también.
- No se quita una letra de más que está en una pareja sin partirla antes.
- El Corolario U₀₁ cubre «cero o una pareja». U₀ da la cota 3. U₁ da la cota 4. D2 necesita 4 en los dos. Alcanza.

### 4.4 Cada cita

| Cita | ¿Las hipótesis se cumplen? |
|---|---|
| Teorema D ← Proposición G | Sí. $S$ tiene continuación; G da una forma. |
| Teorema D ← Teorema L, parte 2 | Sí. Vale para cada forma. Elegir otra lectura de un tramo de un lugar no cambia nada. |
| Teorema D ← inversión de esquemas y Corolario R | Sí, con los hallazgos 2 y 3. |
| Paso 1 ← prueba de (R1) ← Paso 1 del Lema L | Sí. Con $x=p$: $p\in\partial S$; $h_1+2\le p\le h_2-1$; vale $\mathrm{I}(p)$; $\{a,b\}$ está en el segundo hueco. |
| Paso 1 ← Lema A⁺ | Sí. $e,f$ están en $Y^*_{p-1}$ porque $h_1+1\le b_1+1\le p-1$. $a,b$ no, porque $h_2\ge p+1$. $\mathrm{II}(p-2)$ vale: $p-2$ pide y está en $[b_1,p-2]$. |
| Paso 1 ← Lemas M y M′ | Sí. (M0) y (M2) salen de (R1). (M0′) y (M2′) salen de A⁺. $W^*$ está definido: $p\le N-1$ y $p\ge 3$. |
| Paso 2 ← Lema S, puntos 1 y 3 | Sí. Las cotas $p\le N-1$ y $p\ge 3$ salen de (M0) y (M0′). |
| Pasos 3 y 5 ← cuenta K1 | Sí, solo la dirección «si». Ver el hallazgo 4. |
| Paso 6 ← Lema M con $Q=Q_1$ | Sí. $p_1=b_1\le p-2$. Las letras de $A$ tienen rango 0, 1, 2 o el de $\bar y'$. |
| Paso 7 ← Lemas del puente | Sí. Puente II de 0 a $h_1-2$; lugares $2,\dots,h_1-1$ sueltos; $h_1\ge 5$. Puente I de $p$ a $c-1$. |
| Teorema L ← Teorema P y lista de esquemas | Sí. La lista sale de «toda pareja es junta» y de las tablas de tipos. Rehíce la cuenta de las 26 ternas. |
| Teorema L (A1), (A2) ← Lema L | Sí. $x=a_2$ o $x=b_1$ cumple $h_1+1\le x\le h_2-1$, $x\in\partial S$ e $\mathrm{I}(x)$. |
| Teorema L (A4) ← Lemas C′ y L′ | Sí. Con (c2), $a_2=h_2-2$. Los lugares que piden en $[h_1+1,h_2-1]$ están en $[b_1,a_2]$. |
| Teorema P ← Proposición G y Lema T | Sí. Lema T usa (G4) y el Lema de la pareja interior. Su prueba cambia un solo conjunto de $Y$: vale con varias parejas. |
| Lema A ← Lemas C′ y L′ | Sí. En $Y^\#$, $\{a,b\}$ queda en el hueco $p$. El modo II sigue sirviendo a $p-2$ tras el cambio. |
| Corolario D1 ← Corolario L y Teorema D | Sí. |
| Corolario D2 ← D1 y Corolario U₀₁ | Sí. |

### 4.5 Circularidad

No hay. Cada nota cita solo notas anteriores. Un caso para anotar: la undécima usa el Lema H en la forma por clases (Proposición F, Corolario L). La décima lo cita de la novena nota, con pesos. La decimotercera lo prueba por clases. Con el Principio de borde, la versión con pesos alcanza. No es circular. Además, ni la Proposición F ni ese Corolario L están en el camino de D2.

### 4.6 El uso de U en la décima nota, §7

El argumento usa U tal como quedó enunciada. Necesita además el Lema H, en sus dos partes, y el Lema D. No necesita las 616 palabras. Detalle en el hallazgo 1. La cuenta $c\le 18$ vale: a lo sumo ocho especiales, cuatro letras de las dos parejas, cuatro letras de más y dos letras nuevas. Las letras de la ventana son $0,\dots,c-3$: $c$ es la cantidad de letras de $W_{c-2}$ más 2.

## 5. Tabla de dependencias

| Resultado | Nota | Qué usa | Tipo | Alcance del cómputo |
|---|---|---|---|---|
| Lema de clases, Corolario 1 | décima | definición literal | a mano | — |
| Principio de borde | undécima | Lema de clases | a mano | — |
| Lemas del puente I y II | undécima | cuentas $L_t$ | a mano | — |
| Proposición N, Corolario N | undécima | puentes, modos forzados | a mano | — |
| Lema de cancelación, Lema del candidato mínimo | undécima | Corolario N | a mano | — |
| **Teorema U₀** | undécima | lo anterior | asistido | `cota_sin_parejas.cpp`: 2 475 584 candidatos, 14 138 estructuras mínimas, 38 584 palabras. Vale para todo $k$ si el programa es correcto. Fuerza bruta: autor, $k\le 5$; auditor, $k\le 6$. |
| Lema de inversión, Corolario R | duodécima | cuentas $L_t$ | a mano | — |
| Lema de la pareja interior | duodécima | puentes | a mano | — |
| Proposición N₁, Lema del criterio, Lema de bajada, Lemas de tope | duodécima | puentes, inversión | a mano | — |
| **Teorema U₁** | duodécima | lo anterior | asistido | `estructuras_minimas.cpp` y `casos_por_estructura.cpp`: 247 004 estructuras mínimas, 760 248 palabras. Vale para todo $k$ si los programas son correctos. Fuerza bruta: autor, $k\le 4$; revisor, $k=5$; auditor, $k\le 6$. |
| Corolario U₀₁ | duodécima | U₀ y U₁ | asistido | el de U₀ y U₁ |
| Proposición G, (G4) | decimotercera | puentes, modos forzados | a mano | — |
| Lema T, Teorema P | decimotercera | G, pareja interior | a mano | — |
| Lista de esquemas | decimotercera | Teorema P, tablas de tipos | a mano | — |
| Inversión de esquemas | decimotercera | Lema de inversión | a mano, sin prueba escrita | — (hallazgo 2) |
| Lema L con su Paso 1, Lema L′ | decimocuarta | puentes, pareja interior, inversión | a mano | — |
| Lemas C y C′ | decimocuarta | cuentas $L_t$ | a mano | — |
| Teorema L, Corolario L | decimocuarta | G, P, lista, L, L′, C′, inversión | a mano | — |
| Lemas M y M′ | decimoquinta | puentes, pareja interior, (1), (2), inversión | a mano | — |
| Prueba de (R1) | decimoquinta | Lema M, Paso 1 del Lema L | a mano | — |
| Lemas S y A⁺ | decimosexta | Lemas M y M′, (2) | a mano | — |
| **Teorema D** | decimosexta | G, Teorema L, inversión de esquemas, Corolario R, (R1), Lemas M, M′, S, A⁺, puentes, cuenta K1 («si») | a mano | — |
| **Corolario D1** | decimosexta | Corolario L, Teorema D | a mano | — |
| **Corolario D2** | decimosexta | D1, Corolario U₀₁ | asistido | el de U₀ y U₁ |
| Uso de U (décima, §7) | décima | U, Lema H, Lema D | a mano | — |

## 6. Cómputo

*Programas.* [minimos.cpp](auditoria_hipotesis_u/minimos.cpp) y [literal.cpp](auditoria_hipotesis_u/literal.cpp). Los escribí desde las definiciones de las notas. No leí los programas del autor. Tampoco usé `marco.h` del revisor. Comparé con las listas del autor solo al final, con [comparar.py](auditoria_hipotesis_u/comparar.py).

*Qué decide `minimos.cpp`.* Recorre toda palabra de rangos con $k$ letras de más y cualquier cantidad de parejas. Una pareja es un conjunto: cuenta una vez. Decide «tiene continuación» con una búsqueda sobre el destino, lugar por lugar, con memoria. Decide «caso mínimo» con la misma búsqueda sobre cada reducción. Para cada origen con una pareja o más y con continuación, busca una pareja partible.

*Resultados.* Registros: [minimos_k0a5.log](auditoria_hipotesis_u/minimos_k0a5.log) y [minimos_k6.log](auditoria_hipotesis_u/minimos_k6.log).

| $k$ | Palabras | Con continuación | Casos mínimos | Sin parejas | Una pareja | Dos o más |
|---|---|---|---|---|---|---|
| 0 | 52 | 48 | 20 | 20 | 0 | 0 |
| 1 | 1 860 | 1 760 | 72 | 8 | 64 | 0 |
| 2 | 40 020 | 38 612 | 284 | 28 | 256 | 0 |
| 3 | 668 000 | 653 192 | 224 | 16 | 208 | 0 |
| 4 | 9 543 900 | 9 412 864 | 16 | 0 | 16 | 0 |
| 5 | 122 587 500 | 121 555 700 | 0 | 0 | 0 | 0 |
| 6 | 1 456 877 500 | 1 449 399 788 | 0 | 0 | 0 | 0 |

- Con $k\le 6$ hay 616 casos mínimos. Todos tienen $k\le 4$. Ninguno tiene dos parejas o más.
- Los 596 con $k\ge 1$ están en el régimen. La mitad tiene $a$ antes que $b$: 36, 142, 112 y 8 con $k=1$ a 4. Son las 298 palabras de la décima nota.
- *Primera frase de D1, con $k\le 5$.* Todo origen con dos, tres o cuatro parejas y con continuación tiene una pareja partible. Con $k=5$ son 75 331 852 orígenes. Con $k=6$ no corrí este control.
- *Control con una pareja.* Los orígenes con una pareja, con continuación y sin pareja partible son 64, 1 692, 26 040 y 303 496 con $k=1$ a 4. Son las cifras de la decimotercera nota. El control detecta orígenes sin pareja partible cuando existen.

*Comparación con el autor.* Hecha al final. [comparar.log](auditoria_hipotesis_u/comparar.log): las 72 palabras sin parejas coinciden con [cota_sin_parejas.log](cota_sin_parejas.log). Las 544 con una pareja coinciden con [casos_minimos_una_pareja.txt](casos_minimos_una_pareja.txt). Coinciden también estas cifras publicadas: 9 543 900 orígenes con $k=4$; 936 176 con continuación y sin parejas; 3 687 796 con dos parejas y continuación; 49 291 852 con dos parejas y continuación con $k=5$; 1 015 877 500 orígenes con dos parejas o más y $k=6$.

*Control literal.* [literal.cpp](auditoria_hipotesis_u/literal.cpp) usa pesos y el orden de Gale de la décima nota. No usa rangos ni cuentas $L_t$. Registro: [literal.log](auditoria_hipotesis_u/literal.log).

- Las 616 palabras, con pesos al azar dentro de cada clase, con dos semillas. Cada una tiene continuación. Ninguna de sus 1 472 reducciones la tiene. Sin fallas.
- Toda palabra con $k\le 3$: la cuenta literal de «con continuación» coincide con la de `minimos.cpp`, por cantidad de parejas.

*Costo.* Unos 13 minutos de procesador en total. A lo sumo dos procesos a la vez. Los binarios quedaron fuera del repositorio.

## 7. Qué no cubrí

- No rehíce las pruebas largas de las notas undécima y duodécima. Tomé sus enunciados y sus revisiones.
- No leí ni corrí los programas de U₀ y U₁. Con $k\ge 7$, D2 depende de ellos. Mi cómputo cubre $k\le 6$.
- La primera frase de D1 la comprobé por cómputo solo con $k\le 5$.
- No audité la junta entre la ventana de dos pasos y el paso abstracto, salvo $p<h<r<r'$. Tampoco el Lema D ni el Lema H de las notas anteriores.
- No audité la Proposición F ni el Corolario L de la undécima: no están en el camino de D2.
- No hice el cómputo que U permitiría: las fallas con dos parejas y $c\le 18$.
- El control literal cubre las 616 palabras, sus reducciones y todo $k\le 3$. No cubre $k\ge 4$ fuera de esas palabras.
- Durante la auditoría, `CONTINUAR_22.md` pasó a figurar modificado en el árbol de trabajo. No lo modifiqué. Leí la versión de ese momento.
