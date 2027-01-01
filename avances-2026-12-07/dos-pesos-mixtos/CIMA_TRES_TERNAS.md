# La cima en tres ternas: un paso y dos pasos con tres parejas

*23 de diciembre de 2026. Claude Opus (Anthropic), con edición de Claude Fable 5.2, a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Alcance

- La nota trata una palabra $W_c$ con exactamente tres parejas. El Lema de núcleo vale con cualquier cantidad de parejas. La Proposición L vale con tres parejas o más. El Lema S₄ trata cuatro.
- Los Lemas S₃, S₄ y S₃′ son asistidos por cómputo. El control y el programa del revisor dan la misma base.
- Una revisión independiente, de otra instancia de IA, repitió las bases con un programa propio: §11.

## Resumen

- **Lema de núcleo (§2; a mano).** Si $B$ partida y restringida a las letras de las parejas de $W_c$ tiene continuación, $B$ tiene continuación.
- **Lema P₃ (§3; puntos 1 y 2 a mano, punto 3 asistido por cómputo).** Con tres parejas, un criterio en las dos puntas de un núcleo da continuación. Es exacto si $B$ es igual a su núcleo.
- **Proposición L (§4; a mano).** Si las letras 0, 1 y 2 están en tres parejas distintas de $W_c$, la lista creciente está sin salida. Entonces «no separadas» no alcanza con tres parejas.
- **Lemas S₃ y S₄ (§5; reducción a mano, base por cómputo).** Si $W_{c-1}$ no tiene parejas y $W_c$ tiene exactamente tres o cuatro, toda disposición de $W_{c-2}$ tiene cadena de dos pasos.
- **Lema S₃′ (§5; mismo estado).** Lo mismo vale con palabras compatibles, una pareja en $W_{c-1}$ y tres en $W_c$, si dos de las tres están separadas.
- **Consecuencia (§6; mismo estado).** Sea un primer prefijo malo con la cima en exactamente tres ternas. El punto anterior a la cima cierra alguna terna. Si cierra exactamente una, las tres parejas de $W_c$ son cruzadas. Con la cima en exactamente cuatro ternas, el punto anterior también cierra alguna terna.

## 1. Marco y definiciones

Las palabras son abstractas: no pedimos que vengan de un sistema de ternas.

**Definiciones citadas.**

- *Palabra, pareja, suelta, bloque, disposición, prefijo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. $W_c$ tiene las letras $0,\dots,c-1$. El rótulo es el rango de peso.
- *Orden de Gale.* [Puente](DOMINANCIA_DE_UN_LADO.md), §3. $X\preceq Y$ si, para todo umbral, $X$ tiene a lo sumo tantas letras sobre el umbral como $Y$.
- *Servir.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1. Sea $g$ la letra nueva, más pesada que las demás. $V$ sirve a $P$ si vale (i) $|V|=|P|$ y $P\preceq V$, o (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.
- *Transición.* Misma sección. $D\to E$ si cada prefijo de $D$ tiene un servidor en $E$. El prefijo vacío sirve al vacío y el total sirve al total. La definición usa solo los bloques: vale para disposiciones de cualquier conjunto de letras.
- *Continuación.* [Paso por clases](PASO_POR_CLASES.md), §1. $E$ es una continuación de $B$ si $B\to E$.
- *Cadena de dos pasos.* [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7. Es $C\to B\to E$, con $C$, $B$ y $E$ disposiciones de $W_{c-2}$, $W_{c-1}$ y $W_c$. Las letras nuevas son $n=c-2$ y $g=c-1$.
- *Parejas separadas.* Once puntos, §7, Lema P. Las dos letras de una son más livianas que las dos de la otra.
- *Letra genérica.* [Esqueleto](CRITERIO_DEL_ESQUELETO.md), §1. Es una letra $z\le c-3$, suelta en $W_{c-2}$, en $W_{c-1}$ y en $W_c$.
- *Palabras compatibles.* Tres pasos con dos parejas, §1. Ninguna pareja de $W_c$ es una pareja de $W_{c-1}$. Ninguna pareja de $W_c$ es $\{x,c-1\}$ con $x$ en una pareja de $W_{c-1}$. Las palabras de un sistema de ternas son compatibles: dos ternas comparten a lo sumo un punto.

**Definiciones de esta nota.**

- *Sin salida.* $B$ está sin salida si no tiene continuación en $W_c$.
- *Lista.* Es una disposición sin parejas.
- *Letra de más.* Es una letra de $B$ fuera de las parejas de $W_c$. Paso por clases, §1, la define con dos parejas.
- *Parejas cruzadas.* Ningún par de ellas está separado. Entonces la menor letra de cada una pesa menos que la mayor letra de cada otra. Hay un umbral con una letra de cada pareja a cada lado.
- *Partir* $B$. Es escribir cada pareja de $B$ como dos letras sueltas vecinas, en algún orden. Da una lista $B^*$.
- *Núcleo de* $B$. Es una lista $B^*$ restringida a las letras de las parejas de $W_c$. Tiene $2j$ letras si $g$ es suelta en $W_c$, y $2j-1$ si no. Acá $j$ es la cantidad de parejas de $W_c$.
- *Ventana final.* Es un par de palabras $W_{c-1}$, $W_c$ donde toda letra $z\le c-3$ está en una pareja de $W_{c-1}$ o de $W_c$.
- *Caso final.* Es una ventana final con una lista $C$ de las letras $0,\dots,c-3$.

**Complementos.** Sea $T$ el conjunto de letras de $B$ más $g$. Con los tamaños de cada regla:

- (i) equivale a: $T\setminus V\preceq T\setminus P$;
- (ii) equivale a: $T\setminus(P\cup\{g\})\preceq T\setminus V$.

La razón: en cada umbral, la cuenta del complemento es la de $T$ menos la del conjunto. Entonces invertir $B$ y $E$ conserva $B\to E$. Es la forma simétrica del puente, §3.

*Nombres en otras notas.* «Sin salida» es lo que otras notas llaman «muerta». «Palabras compatibles» es el «caso compatible» de la nota citada. «Ventana final» es la versión de dos pasos de «caso irreducible».

## 2. El Lema de núcleo

**Lema H** ([Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2). «Sea $D\to E$ una transición, con letra nueva $g$. Sea $z$ una *letra agregada*: una letra distinta de las demás, con cualquier rango de peso menor que el de $g$. Sea $Q$ un prefijo de $D$ y sea $Q'$ un prefijo de $E$ que sirve a $Q$. Sea $D^+$ la disposición $D$ con el bloque $z$ puesto justo después de $Q$. Sea $E^+$ la disposición $E$ con el bloque $z$ puesto justo después de $Q'$. Entonces $D^+\to E^+$.»

*No depende de la cantidad de parejas.* Su prueba usa dos hechos. Los prefijos de una disposición están encajados. Un servidor de $P$ tiene $|P|$ o $|P|+1$ letras. El enunciado citado agrega: «Las palabras de $D$ y de $E$ son cualesquiera: pueden tener parejas».

**Lema de núcleo (a mano; todo $j$ y todo $c$).** Sea $B$ una disposición de $W_{c-1}$ y sea $B^*$ una partida de $B$. Sea $K$ un conjunto de letras de $B$ que contiene a toda letra de $B$ que está en una pareja de $W_c$. Supongamos que $B^*$ restringida a $K$ tiene continuación en $W_c$ restringida a $K\cup\{g\}$. Entonces $B$ tiene continuación en $W_c$.

*Prueba.* Sea $z$ una letra de $B$ fuera de $K$. Es suelta en $B^*$ y en $W_c$. Pesa menos que $g$. La insertamos en la lista, en su lugar de $B^*$. Sea $Q$ el conjunto de las letras ya presentes que van antes. $Q$ es un prefijo, porque es una lista. Tiene un servidor $Q'$. El Lema H da una transición con $z$ en los dos lados. Repetimos con cada letra que falta. Al final hay una disposición $E$ de $W_c$ con $B^*\to E$. Todo prefijo de $B$ es un prefijo de $B^*$. Entonces $B\to E$. $\square$

*Consecuencia.* Si $B$ está sin salida, todos sus núcleos están sin salida. Para cada $j$ hay una cantidad finita de núcleos.

*Antecedente.* [Paso por clases](PASO_POR_CLASES.md), §1, dice que «tiene continuación» sube al insertar una letra suelta y al unir dos letras vecinas. [Varias parejas](VARIAS_PAREJAS.md), §2, tiene el Lema de inserción. Las dos notas tratan dos parejas en $W_c$. Lo nuevo es el enunciado con cualquier cantidad de parejas.

*Ejemplo.* El punto 1 del Lema P sale de los núcleos con $j=2$ y parejas cruzadas. Son $48+12$. Ninguno está sin salida: es una comprobación por cómputo.

## 3. El Lema P₃

Sea $L=b_1,b_2,\dots$ una lista y sea $\pi=\{x,y\}$ una pareja con $x<y$.

- $\pi$ es *fuerte* en la punta inicial si $\{b_1,b_2\}\preceq\pi\preceq\{b_1,g\}$. Equivale a $\min(b_1,b_2)\le x\le b_1$ y $y\ge\max(b_1,b_2)$.
- $\pi$ es *débil* en la punta inicial si es fuerte, o si $\pi\preceq\{b_1,b_2\}$ y $\{b_1,b_2,b_3\}\preceq\pi\cup\{g\}$.
- En la punta final leemos la lista al revés.

**Lema P₃ (todo $c$).** Supongamos que $W_c$ tiene exactamente tres parejas. Sea $N$ un núcleo de $B$.

1. *$g$ suelta (a mano).* Si una pareja es fuerte en una punta de $N$ y otra pareja es débil en la otra punta, $B$ tiene continuación.
2. *$g$ en una pareja (a mano).* Si dos parejas distintas son fuertes, una en cada punta de $N$, $B$ tiene continuación.
3. *Exactitud (asistida por cómputo).* Si $B=N$, las condiciones de 1 y 2 son también necesarias.

*Prueba de 1.* Por el Lema de núcleo alcanza con $B=N=b_1,\dots,b_6$. Sea $\pi$ fuerte en una punta y $\pi'$ débil en la otra. Por inversión, $\pi$ está en la inicial. Sea $\pi''$ la tercera pareja. Sea $B_k$ el conjunto de las primeras $k$ letras. $B_6$ es el total.

*Si $\pi'$ es fuerte*, tomamos $E=[\pi]\,g\,[\pi'']\,[\pi']$. Sus prefijos tienen 2, 3, 5 y 7 letras.

| Prefijo | Servidor | Regla | Razón |
|---|---|---|---|
| $B_1$ | 2 letras | (ii) | $\pi\preceq\{b_1,g\}$ |
| $B_2$ | 2 letras | (i) | $\{b_1,b_2\}\preceq\pi$ |
| $B_3$ | 3 letras | (i) | $\{b_1,b_2\}\preceq\pi$ y $b_3<g$ |
| $B_4$ | 5 letras | (ii) | por complementos: $\{b_5,b_6\}\preceq\pi'$ |
| $B_5$ | 5 letras | (i) | por complementos: $\pi'\preceq\{b_6,g\}$ |

*Si no*, tomamos $E=[\pi]\,[\pi'']\,[\pi']\,g$. Sus prefijos tienen 2, 4, 6 y 7 letras. $B_1$ y $B_2$ quedan como antes.

| Prefijo | Servidor | Regla | Razón |
|---|---|---|---|
| $B_3$ | 4 letras | (ii) | por complementos: $\{b_4,b_5,b_6\}\preceq\pi'\cup\{g\}$ |
| $B_4$ | 4 letras | (i) | por complementos: $\pi'\cup\{g\}\preceq\{b_5,b_6,g\}$ |
| $B_5$ | 6 letras | (ii) | el de 6 letras es $B_5\cup\{b_6\}$, y $b_6<g$ |

*Prueba de 2.* Ahora $N=b_1,\dots,b_5$. Sean $\pi$ y $\pi'$ las fuertes de las puntas inicial y final. Tomamos $E=[\pi]\,[\pi'']\,[\pi']$. $B_1$ y $B_2$ usan el prefijo de 2 letras, como antes. $B_3$ usa el de 4 letras por (ii): por complementos es $\{b_4,b_5\}\preceq\pi'$. $B_4$ usa el de 4 letras por (i): por complementos es $\pi'\preceq\{b_5,g\}$. $\square$

*Cómputo de 3.* El control compara el criterio con una búsqueda en los 12 600 núcleos. Con $g$ suelta son 10 800, y 3306 están sin salida. Con $g$ en una pareja son 1800, y 788 están sin salida. No hay discrepancias.

*Control del lema.* El control recorre toda $B$ y toda $W_c$ compatible, con $c\le9$. No halla violaciones. «Excepción» cuenta las $B$ sin ningún núcleo que cumpla el criterio.

| $c$ | casos | sin salida | excepción |
|---|---|---|---|
| 6 | 3420 | 1320 | 1364 |
| 7 | 216 720 | 54 024 | 81 016 |
| 8 | 8 940 960 | 1 429 250 | 3 203 704 |
| 9 | 310 746 240 | 31 936 518 | 108 120 096 |

La excepción no es exacta. Con $c=6$ la palabra $W_6$ no tiene sueltas.

## 4. «No separadas» no alcanza con tres parejas

El punto 1 del Lema P dice: con dos parejas no separadas, toda $B$ tiene continuación. Con tres parejas el análogo es falso.

**Proposición L (a mano; todo $c$).** Supongamos que las letras 0, 1 y 2 están en tres parejas distintas de $W_c$. Entonces la lista $B=0,1,\dots,c-2$ está sin salida.

*Prueba.* Sea $B_k=\{0,\dots,k-1\}$. Sea $V$ un conjunto de $k+1$ letras con $V\preceq B_k\cup\{g\}$. Las $k$ letras más livianas de $V$ son a lo sumo $0,\dots,k-1$, una a una. Entonces son esas: $V\supseteq B_k$.

Supongamos que $E$ es una continuación. $W_c$ tiene al menos tres parejas. Sea $\pi$ la segunda pareja de $E$, en los lugares $h$ y $h+1$. Antes hay una pareja: $h\ge3$. Después hay otra: $h+1\le c-2$. $E$ no tiene prefijo de $h$ letras. Entonces a $B_h$ lo sirve el prefijo de $h+1$ letras, por (ii). Ese prefijo contiene a $B_h$, y entonces a 0, 1 y 2. Pero solo contiene letras de dos parejas. Es una contradicción. $\square$

**Contraejemplo con $c=7$.** $W_7$ tiene las parejas cruzadas $\{0,3\}$, $\{1,4\}$, $\{2,5\}$ y la letra suelta $6=g$. $W_6$ no tiene parejas. $B=0\,1\,2\,3\,4\,5$. Acá $h$ es 3 o 4.

- *$h=3$.* $E$ empieza con dos parejas. El prefijo $\{0,1,2\}$ pide un prefijo de 4 letras que contenga a 0, 1 y 2. Dos parejas tienen solo dos de esas letras.
- *$h=4$.* $E$ empieza con dos parejas y la letra 6. El prefijo $\{0,1,2,3\}$ pide un prefijo de 5 letras que lo contenga. Falta otra vez una de 0, 1 y 2.

Una fuerza bruta en las 24 disposiciones de $W_7$ lo confirma.

**Cifras (cómputo).** Con $c=7$ y parejas cruzadas hay 86 688 casos, y 18 256 están sin salida. Con $c=8$ son 3 576 384 y 455 152. La Proposición L se comprobó con $c$ de 6 a 10 y con tres y cuatro parejas.

*Lectura.* La proposición vale con cualquier cantidad de letras sueltas. Entonces un lema de un paso para toda $B$ no da la cima llena.

## 5. Dos pasos

### 5.1. La reducción

**Lema de reducción (a mano).** Sean $W_{c-1}$ y $W_c$ dos palabras. Sea $C$ una disposición de una palabra $W_{c-2}$ cualquiera. Partimos todas las parejas de $C$. Después quitamos de las tres palabras toda letra genérica. Bajamos los rótulos sin cambiar el orden de peso. Queda un caso final. Si ese caso final tiene cadena, $C$ tiene cadena.

*Prueba.* Sea $C^*$ la partida de $C$. Es una lista: toda letra $z\le c-3$ es suelta en ella. Las genéricas son entonces las letras $z\le c-3$ sueltas en $W_{c-1}$ y en $W_c$. Al quitarlas, toda letra que queda de $C^*$ está en una pareja de $W_{c-1}$ o de $W_c$. Es un caso final. Las letras $n$ y $g$ no se quitan.

Sea $C'\to B'\to E'$ una cadena del caso final. Insertamos las genéricas de a una, cada una en su lugar de $C^*$. Sea $Q$ el prefijo de la lista anterior a $z$. Sea $Q'$ un servidor de $Q$ en la disposición del medio. Sea $Q''$ un servidor de $Q'$ en la de arriba. Ponemos $z$ después de $Q$, de $Q'$ y de $Q''$. La letra $z$ pesa menos que $n$ y que $g$. El Lema H da las dos transiciones. Es el Corolario (hilo en una ventana) de la nota citada, §2. Al final hay una cadena $C^*\to B\to E$. Todo prefijo de $C$ es un prefijo de $C^*$. Entonces $C\to B\to E$. $\square$

*Qué se conserva.* Las parejas de $W_{c-1}$ y de $W_c$ no cambian. Tampoco cambian su cantidad, su separación ni la compatibilidad: la última habla solo de igualdades entre letras, y la letra $c-1$ sigue siendo la nueva.

*Cota.* Supongamos que $W_{c-1}$ tiene $i$ parejas y $W_c$ tiene $j$. En una ventana final, las $c-2$ letras de $C$ están en esas parejas. Entonces $c-2\le2(i+j)$. Además $2j\le c$.

*Antecedente.* Es el Método de [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §2. Esa nota lo escribe con dos parejas en $W_c$. El método aparece antes en [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §3: Proposición R, cota y método.

### 5.2. Los lemas

| Lema | Parejas de $W_{c-1}$ | Parejas de $W_c$ | Hipótesis | $c$ en los casos finales | Ventanas finales | Listas |
|---|---|---|---|---|---|---|
| S₃ | 0 | 3 | ninguna | 6 a 8 | 60 | 14 760 |
| S₄ | 0 | 4 | ninguna | 8 a 10 | 420 | 5 367 600 |
| S₃′ | 1 | 3 | compatibles, dos separadas en $W_c$ | 6 a 10 | 2358 | 14 973 984 |

**Lemas S₃, S₄ y S₃′ (reducción a mano, base por cómputo; todo $c$).** Con las palabras de cada renglón, toda disposición de toda palabra $W_{c-2}$ tiene una cadena $C\to B\to E$.

*Prueba.* El Lema de reducción lleva cada $C$ a un caso final del mismo renglón. La cota da los valores de $c$. El control recorre todos los casos finales. Todos tienen cadena. $\square$

- Con $W_{c-1}$ sin parejas, las dos palabras son siempre compatibles.
- En S₃′ no pedimos compatibilidad con $W_{c-2}$.
- *Dato del revisor.* S₃′ vale también sin la hipótesis «compatibles». Hay 450 ventanas finales no compatibles, con 126 360 listas. Todas tienen cadena. El control de esta nota no las recorre: el enunciado conserva la hipótesis.
- El control verifica cada cadena con la definición literal, sin su tabla ni su búsqueda. Cuenta las ventanas de dos maneras. Las cuentas coinciden.

### 5.3. El caso cruzado con una pareja en el medio

Sin parejas separadas, S₃′ es falso. Son 1572 ventanas finales compatibles. En 20 hay listas sin cadena: 1808 en total. Llamamos $\Gamma$ a las seis ternas de parejas cruzadas de las letras 0 a 5:

$\{0,3\}\{1,4\}\{2,5\}$; $\{0,3\}\{1,5\}\{2,4\}$; $\{0,4\}\{1,3\}\{2,5\}$; $\{0,4\}\{1,5\}\{2,3\}$; $\{0,5\}\{1,3\}\{2,4\}$; $\{0,5\}\{1,4\}\{2,3\}$.

| $c$ | Pareja de $W_{c-1}$ | Parejas de $W_c$ | Ventanas | Listas sin cadena |
|---|---|---|---|---|
| 6 | $\{2,4\}$ | $\{0,4\}\{1,5\}\{2,3\}$ o $\{0,5\}\{1,4\}\{2,3\}$ | 2 | 8 |
| 6 | $\{3,4\}$ | cada una de $\Gamma$ | 6 | 72 |
| 9 | $\{6,7\}$ | cada una de $\Gamma$ | 6 | 576 |
| 10 | $\{6,7\}$ | cada una de $\Gamma$ | 6 | 1152 |

El [registro](cima_tres_ternas.log) da cada ventana con una lista sin cadena. Por el Lema de reducción, toda $C$ sin cadena, con esas cantidades de parejas, se reduce a una de esas 20 ventanas.

*Antecedente.* La falla con parejas cruzadas ya estaba en [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, «El límite de la hipótesis». Esa nota da 92 fallas con $c=6$ y 1620 con $c=7$. Da el ejemplo $\{3,4\}$, $\{0,3\}\{1,4\}\{2,5\}$, $C=0\,1\,2\,3$. De las 92, 80 son listas: son las de la tabla. Las otras 12 tienen parejas en $W_4$. Lo nuevo es la lista completa de ventanas finales.

## 6. Consecuencia para un primer prefijo malo

Un punto *cierra* una terna si es su punto más pesado (Once puntos, §7, Consecuencia 5).

**Consecuencia (depende de S₃, S₄ y S₃′).** Sea $M$ un primer prefijo malo con cima $c$.

1. Si la cima está en exactamente tres ternas, el punto $c-1$ cierra alguna terna.
2. Si además $c-1$ cierra exactamente una terna, las tres parejas de $W_c$ son cruzadas.
3. Si la cima está en exactamente cuatro ternas, el punto $c-1$ cierra alguna terna.

*Prueba.* Las parejas de $W_{c-1}$ son las ternas que cierra $c-1$. Supongamos que falla uno de los tres puntos. Entonces las palabras $W_{c-1}$ y $W_c$ cumplen la hipótesis de S₃, de S₃′ o de S₄. Son compatibles, porque $M$ es un sistema de ternas. El prefijo de los puntos $0,\dots,c-2$ es un prefijo propio de $M$. Es bueno, por la definición de primer prefijo malo ([Diez puntos](DIEZ_PUNTOS_POR_CAPAS.md), §1). Su pila termina en una disposición $C$ de $W_{c-2}$. El lema da $C\to B\to E$. La pila con $B$ y $E$ es una pila de $M$. Es una contradicción. $\square$

*Lugar entre los resultados previos.* La Consecuencia 10 de [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §6, dice, con la cima en exactamente tres ternas: $W_{c-1}$ tiene dos parejas o más, o $W_{c-2}$ tiene alguna. En el punto 2, esa consecuencia da además que $W_{c-2}$ tiene alguna pareja. Sin parejas en $W_{c-1}$, el revisor de Once puntos no halló fallas hasta $c=8$, con tres y cuatro parejas arriba. S₃ y S₄ no tienen tope de $c$. Hay un dato de revisor más fuerte que la Consecuencia 10: la «Consecuencia 10 reforzada» de la [revisión de Tres pasos](REVISION_TRES_PASOS_DOS_PAREJAS.md), §6.1. Dice: $W_{c-1}$ tiene tres parejas o más, o $W_{c-2}$ tiene alguna. Es un dato, no un lema.

## 7. Datos

Son cómputos. No son resultados generales.

**Casos mínimos.** Un caso mínimo tiene continuación y ninguna reducción suya la tiene. Una reducción parte una pareja de $B$ o quita una letra suelta de más (Paso por clases, §1). La *clase* de una letra de más dice entre cuáles letras de las parejas de $W_c$ pesa. Contamos solo las $B$ con cada clase en orden creciente y con a lo sumo tres parejas.

| Letras de más | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $j=2$, separadas, $g$ suelta | 20 | 72 | 284 | 224 | 16 |
| $j=3$, $g$ suelta | 8912 | 99 692 | 867 358 | no corrido | no corrido |
| $j=3$, $g$ en una pareja | 1044 | 11 914 | 107 272 | 472 792 | no corrido |

El primer renglón coincide con los datos del revisor de [Forma normal](FORMA_NORMAL.md), citados en el [relevo](CONTINUAR_22.md), «Undécima nota». Con $j=3$ hay casos mínimos con dos y con tres parejas en $B$.

**Fallas de dos pasos con las tres palabras compatibles.** Un caso es una $C$ con continuación en $W_{c-1}$. Falla si no tiene cadena. Los totales ya están en Once puntos, §7. El reparto por pares de parejas separadas es nuevo.

| $c$ | $j$ | casos | fallas | 0 pares | 1 par | 2 pares | 3 pares |
|---|---|---|---|---|---|---|---|
| 7 | 2 | 862 056 | 16 | 0 | 16 | – | – |
| 7 | 3 | 512 708 | 6604 | 6362 | 226 | 0 | 16 |
| 8 | 2 | 44 368 670 | 144 | 0 | 144 | – | – |
| 8 | 3 | 55 183 730 | 110 104 | 105 186 | 3720 | 834 | 364 |

Con $j=2$ toda falla tiene parejas separadas. Con $j=3$, más del 95 % de estas fallas tiene parejas cruzadas.

## 8. Intentos fallidos

- *«Con parejas cruzadas y una letra suelta, toda $B$ continúa.»* Falso: §4.
- *«La vuelta de la Proposición L.»* Falso. Con $c=7$ hay 18 palabras $W_7$ con tres parejas, fuera de la hipótesis, con la lista creciente sin salida.
- *«S₃ sale de las listas universales.»* Sean $U_i$ las letras $0,\dots,c-3$ en orden creciente, con $c-2$ en el lugar $i$ (Once puntos, Proposición U). Con $c=8$ y $W_8$ con $\{0,3\}\{1,4\}\{2,5\}$, ninguna $U_i$ tiene continuación. Pasa en las seis de $\Gamma$.
- *«S₃′ vale con parejas cruzadas.»* Falso: §5.3. Ya figuraba en Once puntos, §7, con $c=6$ y 7.
- *«S₃′ vale con cuatro parejas en $W_c$, dos separadas.»* Falso con $c=8$: 58 ventanas finales. Ejemplo: $W_7$ con $\{4,5\}$, $W_8$ con $\{0,1\}\{2,4\}\{3,5\}\{6,7\}$ y $C=0\,4\,2\,3\,5\,1$.
- *Un criterio exacto por casos mínimos.* No lo hallamos con $j=3$. Las cuentas crecen en el alcance del §7.

## 9. Qué dice y qué no dice

- No trata dos parejas o más en $W_{c-1}$.
- No resuelve las parejas cruzadas con una pareja en $W_{c-1}$. Ahí hay fallas.
- No prueba «la cima en cuatro ternas o más». No descarta la cima en tres ternas.
- No prueba la cima llena, M0 ni T3-D.
- No usa la Hipótesis U ni los resultados que dependen de ella.
- No prueba la conjetura de Stanley ni la Conjetura A.

**De qué depende.**

| Resultado previo | Dónde se usa | Estado |
|---|---|---|
| Lema H y su Corolario (Tres pasos con dos parejas, §2) | §2, §3, §5 | a mano, con revisión por IA |
| Forma simétrica (puente, §3) | §3 | a mano; el §1 repite la cuenta |
| Definición de primer prefijo malo (Diez puntos, §1) | §6 | definición |
| Base de S₃, S₄ y S₃′ | §5, §6 | cómputo; el control y el programa del revisor coinciden |
| Exactitud del Lema P₃ (punto 3) y datos de los §§4, 7 y 8 | §3, §4, §7, §8 | cómputo; ningún lema los usa |

El Lema P, el Hecho 8 y la Consecuencia 10 se citan como contexto o control. Las pruebas de los §§2 a 5 no los usan. La lectura final del §6 usa la Consecuencia 10.

## 10. Programas

- [control_cima_tres_ternas.cpp](control_cima_tres_ternas.cpp). Compilar: `c++ -O2 -std=c++17 -o control_cima_tres_ternas control_cima_tres_ternas.cpp`. Correr todo: `./control_cima_tres_ternas`. Correr solo los casos finales: `./control_cima_tres_ternas 4`.
- [cima_tres_ternas.log](cima_tres_ternas.log). Es la salida de la corrida completa.

La parte 1 repite además cifras publicadas de Once puntos, §7: 32, 420, 5244 y 65 674 disposiciones sin salida con $j=2$ y $c=5$ a 8. Con $j\le1$ y $c\le8$ no halla ninguna: es el Hecho 8.

## 11. Revisión

La revisión es de Claude Opus 5.6, otra instancia de IA. Está en [REVISION_CIMA_TRES_TERNAS.md](REVISION_CIMA_TRES_TERNAS.md), con su programa en [revision_cima_tres_ternas](revision_cima_tres_ternas/). El revisor no corrió el control de esta nota.

- *Veredicto.* No halló errores graves ni medios. A su juicio cierran las pruebas a mano: el Lema de núcleo, el Lema P₃ en sus puntos 1 y 2, la Proposición L, el Lema de reducción con su cota, y la Consecuencia.
- *Hallazgos.* Nueve menores. Están aplicados: antecedentes sin citar, nombres, la tabla «De qué depende», el Resumen y el Alcance. Queda sin aplicar una nota de estilo: algunas frases con fórmulas pasan de 15 palabras.
- *Qué rehízo por cómputo.* Las tres bases completas, con programa propio: 60, 420 y 2358 ventanas finales, todas con cadena. Las 20 ventanas con falla del caso cruzado, con una lista por ventana confirmada por fuerza bruta. La exactitud del Lema P₃ en 12 600 núcleos. El contraejemplo de $c=7$. Sus cifras coinciden con el registro.
- *Dato del revisor.* El Lema S₃′ vale también sin la hipótesis «compatibles»: §5.2.
- *Qué no cubrió.* Los núcleos con cuatro parejas. Las celdas «no corrido» de las tablas. Buscó antecedentes por palabras, sin leer todas las notas enteras.

*Lo que la revisión no cambia.* La nota no descarta la cima en tres ternas. Ningún humano revisó este texto.
