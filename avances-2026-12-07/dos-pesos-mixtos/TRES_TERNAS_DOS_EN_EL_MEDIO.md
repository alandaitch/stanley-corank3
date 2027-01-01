# La cima en tres ternas con dos parejas en el medio

*23 de diciembre de 2026. Claude Opus (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Revisión independiente por otra instancia de IA: §10.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

Esta nota sigue a [La cima en tres ternas](CIMA_TRES_TERNAS.md) y a [El caso cruzado](CASO_CRUZADO_TRES_TERNAS.md). Las citamos como «la decimoctava nota» y «la decimonovena nota».

## Alcance

- Trata una cima en exactamente tres ternas. El punto $c-1$ cierra exactamente dos ternas.
- Con tres ternas cerradas por $c-1$ da solo cuentas de casos finales.
- No descarta el caso. Da hipótesis bajo las que no hay fallas, y una familia de fallas para todo $c$.
- Toda cifra sale del [registro](medio_doble.log) del control.
- Otra instancia de IA la revisó y rehízo las cifras con un programa propio: §10.

## Resumen

- **Casos finales (§2; cómputo completo).** Con dos parejas en $W_{c-1}$ y $c$ de 6 a 10 hay 106 350 ventanas finales. En 1012 hay fallas. Con tres parejas y $c\le8$ hay 9690 ventanas, y 204 tienen fallas.
- **Lema K (§3; reducción a mano, base por cómputo).** Con parejas del medio no separadas y $|L|\le8$, cuatro condiciones sobre el medio y la cima dan cadena a toda $C$. Una de ellas vale con $|L|\le9$.
- **Lema K′ (§3; mismo estado).** Sean el medio no separado, $n$ fuera de las parejas del medio y $|L|\le8$. Si una pareja del medio va entera antes que la otra en $C$, hay cadena. Sin «$n$ fuera del medio» es falso.
- **Lema Q (§3; mismo estado, $|L|\le6$).** Con parejas del medio separadas, una condición sobre la cima y $C$ fuera de la excepción del Lema P dan cadena.
- **Proposición J (§4; a mano, todo $c\ge6$).** Hay fallas con cualquier cantidad de letras genéricas.
- **Consecuencia Z (§5; asistida por cómputo).** Restringe la forma de un primer prefijo malo en este caso.
- **Tres pasos (§6; dato).** Con $c=6$ hay 28 excepciones de tres pasos. Con $c=7$ no hay ninguna.

## 1. Marco y definiciones

Escribimos $n=c-2$ y $g=c-1$. Son las letras nuevas de $W_{c-1}$ y de $W_c$.

**Definiciones citadas.**

- *Palabra, pareja, suelta, bloque, disposición, prefijo, pila, primer prefijo malo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. El rótulo de una letra es su rango de peso.
- *Orden de Gale, servir, transición, continuación.* Decimoctava nota, §1. $X\preceq Y$ si, en todo umbral, $X$ tiene a lo sumo tantas letras arriba como $Y$.
- *Cadena de dos pasos.* Es $C\to B\to E$, con $C$, $B$ y $E$ disposiciones de $W_{c-2}$, $W_{c-1}$ y $W_c$.
- *Lista, partir, parejas separadas, parejas cruzadas, ventana final, caso final, letra genérica.* Decimoctava nota, §1.
- *Palabras compatibles, cerrar una terna.* Decimonovena nota, §1. Las palabras de un sistema de ternas son compatibles.
- *Herencia.* Decimonovena nota, §1. Partir una pareja de una $C$ sin cadena da una sin cadena. Quitar una genérica también.
- *Forma simétrica.* [Puente](DOMINANCIA_DE_UN_LADO.md), §3. Invertir el orden de las disposiciones de una cadena da una cadena.

**Definiciones de esta nota.**

- *Medio y cima.* Las parejas del medio son las de $W_{c-1}$. Las de la cima son las de $W_c$.
- *$L$.* Es el conjunto de las letras $z\le c-3$ que están en una pareja del medio o de la cima. En una ventana final, $|L|=c-2$.
- *Muerta.* $C$ es muerta si no tiene continuación en $W_{c-1}$.
- *Cerrada.* $C$ es cerrada si no tiene cadena de dos pasos.
- *Falla.* Es una $C$ cerrada con continuación en $W_{c-1}$.
- *Excepción.* Sean $\{a_1,b_1\}$ y $\{a_2,b_2\}$ las parejas del medio, con $a_1<b_1<a_2<b_2$. $C$ está en la excepción si toda letra $z$ de $C$ con $a_2\le z\le b_2$ tiene su bloque estrictamente entre el de $a_1$ y el de $b_1$.

*Por qué contamos fallas.* Sea $M$ un primer prefijo malo con cima $c$. El prefijo $0,\dots,c-2$ es bueno. Sea una pila del prefijo $0,\dots,c-1$, que también es bueno. Sin su último paso, termina en una $C$ con continuación en $W_{c-1}$. Si $M$ es malo, esa $C$ no tiene cadena: es una falla. Las pruebas de esta nota no usan este párrafo.

**Resultados previos que usamos.**

- **Lema P** ([Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7; a mano). Sea $W_c$ con exactamente dos parejas. (1) Si no están separadas, toda disposición de $W_{c-1}$ tiene continuación. (2) Si están separadas, toda disposición fuera de la excepción tiene continuación. Acá lo aplicamos un paso más abajo: a $C$ y a $W_{c-1}$.
- **Lema H y su Corolario** ([Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2; a mano). Una letra más liviana que las letras nuevas entra en una cadena por un hilo de servidores.
- **Lema de reducción** (decimoctava nota, §5.1; a mano). Partimos las parejas de $C$ y quitamos toda genérica. Queda un caso final. Si ese caso tiene cadena, $C$ tiene cadena. Las parejas del medio y de la cima no cambian. Tampoco cambian su orden de peso ni la compatibilidad.

*Consecuencia del Lema P, punto 1.* Si las parejas del medio no están separadas, toda $C$ tiene continuación. Entonces ahí cerrada y falla son lo mismo. El control lo comprueba en las 8320 ventanas finales de ese tipo con $c\le8$.

*Aviso de homónimos.* Los nombres de los enunciados valen dentro de esta nota. [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md) trata otro caso: dos parejas en $W_c$. Los nombres J, K, K′, Q y Z son de esta nota. En la carpeta de las notas no tienen homónimos. Fuera de ella, otras carpetas usan «Lema K» para otro tema.

## 2. Casos finales

Estado: cómputo completo en cada fila. Las palabras son compatibles. Cuenta listas $C$ de las letras $0,\dots,c-3$.

| parejas del medio | $c$ | ventanas | con falla | fallas | con cerradas | cerradas |
|---|---|---|---|---|---|---|
| 2 | 6 | 30 | 11 | 140 | 15 | 204 |
| 2 | 7 | 1200 | 90 | 2074 | 442 | 12 762 |
| 2 | 8 | 11 250 | 145 | 5320 | 3832 | 514 160 |
| 2 | 9 | 37 800 | 288 | 15 320 | no contado | no contado |
| 2 | 10 | 56 070 | 478 | 63 800 | no contado | no contado |
| 3 | 7 | 120 | 9 | 316 | 120 | 6620 |
| 3 | 8 | 9570 | 195 | 7340 | 9570 | 2 567 468 |

*Cota.* Con dos parejas en el medio, la cota de la decimoctava nota da $c\le12$. Las filas con $c=11$ y $c=12$ no están completas. El §3 usa solo la condición (b) con $c=11$.

*Antecedente.* La [revisión de Dos parejas en el medio](REVISION_DOS_PAREJAS_EN_EL_MEDIO.md), §4.9, ya contó fallas compatibles con tres parejas en $W_c$. Da 270 con $c=6$ y 6604 con $c=7$, sin desglosar el medio. Con tres parejas en el medio y $c=7$ da 376. Según el revisor de esta nota, cierran con nuestras cifras: $270=92+140+38$ y $6604=1620+3204+1404+376$. Ahí 92 y 1620 son de una pareja en el medio. Las 140, 38, 3204 y 1404 son del §6. La [revisión de Tres pasos con una pareja abajo](REVISION_TRES_PASOS_UNA_PAREJA.md), §4.4, contó fallas con tres parejas en $W_c$ y $c$ de 6 a 8. Lo nuevo acá es el desglose por parejas del medio, la clasificación y las filas de $c$ de 8 a 10.

*Cerradas y fallas.* Casi todas las cerradas con medio separado son muertas. Con tres parejas en el medio, todas las ventanas de $c\le8$ tienen cerradas.

**Por separación, con dos parejas en el medio.** Cada celda da ventanas con falla sobre ventanas. Es la suma de $c=6$ a 10. El registro da cada $c$.

| pares separados en la cima | medio no separado | medio separado |
|---|---|---|
| 0 (cima cruzada) | 220 / 28 000 | 359 / 14 540 |
| 1 | 126 / 18 928 | 29 / 9432 |
| 2 | 189 / 19 128 | 10 / 9232 |
| 3 | 65 / 4844 | 14 / 2246 |

- Con medio separado y cima no cruzada no hay fallas con $c\le8$. Aparecen con $c=9$ y $c=10$.
- Con medio no separado hay fallas con cualquier separación de la cima.
- Las ventanas con falla crecen con $c$: 11, 90, 145, 288 y 478. No hallamos pocas familias, como las tres de la decimonovena nota.

## 3. Hipótesis sin fallas

Las cuatro condiciones siguientes hablan del medio y de la cima. Sea $\mu$ la letra más pesada de las parejas del medio.

- (a) Alguna letra $z\le c-3$ de la cima pesa más que $\mu$.
- (b) Alguna pareja de la cima tiene sus dos letras más pesadas que $\mu$.
- (c) Ninguna letra está a la vez en una pareja del medio y en una de la cima.
- (d) Alguna pareja del medio tiene sus dos letras más livianas que toda letra de la cima.

**Lema K (reducción a mano, base por cómputo).** Supongamos lo siguiente:

- $W_{c-1}$ tiene exactamente dos parejas, no separadas;
- $W_c$ tiene exactamente tres parejas;
- $W_{c-1}$ y $W_c$ son compatibles;
- vale (a), (b), (c) o (d);
- $|L|\le8$; con (b) alcanza $|L|\le9$.

Entonces toda disposición $C$ de toda palabra $W_{c-2}$ tiene cadena de dos pasos.

*Prueba.* Las cuatro condiciones usan solo letras de parejas y su orden de peso. El Lema de reducción las conserva. También conserva $L$ y la separación. Lleva $C$ a un caso final con $c=|L|+2$. Ahí toda lista tiene continuación, por el Lema P, punto 1. El control, parte 3, recorre las ventanas finales con $c$ de 6 a 10 que cumplen alguna condición. No hay fallas. Entonces toda lista tiene cadena. La parte 10 hace lo mismo con (b) y $c=11$. $\square$

| condición | ventanas, $c=6$ a 10 | fallas |
|---|---|---|
| (a) | 22 606 | 0 |
| (b) | 9604 | 0 |
| (c) | 3780 | 0 |
| (d) | 600 | 0 |
| alguna | 26 330 | 0 |
| (b), $c=11$ | 3840 | 0 |

**Lema K′ (mismo estado; $|L|\le8$).** Supongamos las tres primeras hipótesis del Lema K. Supongamos que $n$ no está en las parejas del medio. Sea $C$ una disposición de $W_{c-2}$. Supongamos que todo bloque con letras de una pareja del medio va antes que todo bloque con letras de la otra. Entonces $C$ tiene cadena.

*La hipótesis sobre $n$ es necesaria.* La Proposición J (§4) da fallas con $n$ en el medio. Ejemplo con $c=6$: $W_5=\{1,3\}\{2,4\}$, $W_6=\{0,5\}\{1,2\}\{3,4\}$ y $C=1\,0\,3\,2$. La pareja $\{1,3\}$ va entera antes que la letra 2, y $C$ es una falla.

*Prueba.* Ningún bloque de $C$ tiene letras de las dos parejas. Entonces partir conserva la hipótesis. Quitar genéricas también. Queda un caso final con $c\le10$. El control recorre las 48 884 ventanas finales de este tipo. Hay fallas en 111: 8102 listas. En ninguna una pareja del medio va antes que la otra. $\square$

**Lema Q (mismo estado; $|L|\le6$).** Supongamos lo siguiente:

- $W_{c-1}$ tiene exactamente dos parejas, separadas;
- $W_c$ tiene exactamente tres parejas;
- $W_{c-1}$ y $W_c$ son compatibles;
- la cima tiene al menos dos pares de parejas separadas, o vale (b);
- $|L|\le6$.

Sea $C$ una disposición de $W_{c-2}$ fuera de la excepción. Entonces $C$ tiene cadena.

*Prueba.* Es el método del Lema C de la decimonovena nota, §4.

- *Testigo.* $C$ está fuera de la excepción. Entonces hay una letra $z_0$ de $C$, con $a_2\le z_0\le b_2$, cuyo bloque no está estrictamente entre los de $a_1$ y $b_1$.
- *Partir.* Partimos $C$. Si $z_0$ comparte bloque con $a_1$ o con $b_1$, la ponemos del lado de afuera. La lista queda fuera de la excepción.
- *Quitar.* Quitamos toda genérica distinta de $z_0$. La lista sigue fuera de la excepción. La hipótesis se conserva.
- *Base.* Si $z_0\in L$, queda un caso final con $c\le8$. Si no, queda una ventana con una sola letra fuera de $L$, que es $z_0$, y $c\le9$. Entonces $a_2<z_0<b_2$. El control no halla fallas en esas ventanas. Por el Lema P, punto 2, la lista tiene continuación. Entonces tiene cadena.
- *Volver.* El Corolario del Lema H pone otra vez las genéricas. Todo prefijo de $C$ es un prefijo de la partida. $\square$

| $c$ | casos finales | fallas | ventanas con testigo genérico | fallas |
|---|---|---|---|---|
| 6 | 2 | 0 | – | – |
| 7 | 106 | 0 | 2 | 0 |
| 8 | 1228 | 0 | 150 | 0 |
| 9 | 4580 | 0 | 1959 | 0 |
| 10 | 7196 | 5184 listas en 24 ventanas; 4416 fuera de la excepción | no recorrido | – |

La fila de $c=9$ sin testigo no entra en la base. La fila de $c=10$ es el límite del §7.

## 4. Fallas con cualquier cantidad de genéricas

**Proposición J (a mano; todo $c\ge6$).** Escribimos $y=c-6$, $a=c-5$, $b=c-4$ y $m=c-3$.

- $W_c$ tiene las parejas $\{y,g\}$, $\{a,b\}$ y $\{m,n\}$, y ninguna más.
- $W_{c-1}$ tiene las parejas $\{a,m\}\{b,n\}$, o $\{a,n\}\{b,m\}$, y ninguna más.
- $W_{c-2}$ no tiene parejas.

Sea $C$ una lista de $0,\dots,c-3$. Supongamos que, entre $y$, $a$, $b$ y $m$, la letra $y$ no es la primera ni la última de $C$. Entonces $C$ es una falla.

Las palabras $W_{c-1}$ y $W_c$ son compatibles: sus cinco ternas comparten a lo sumo un punto de a dos.

*Prueba.* Las parejas del medio no están separadas. Por el Lema P, punto 1, $C$ tiene continuación. Supongamos una cadena $C\to B\to E$.

El *núcleo* son las letras mayores o iguales que $y$. En $C$ son $y,a,b,m$. En $B$ se agrega $n$. En $E$ se agrega $g$. Escribimos $X_k$ para el prefijo de $k$ letras de $X$, si existe.

*Regla de la pareja.* Supongamos que $B$ tiene una pareja en los lugares $l+1$ y $l+2$. Entonces $B$ no tiene prefijo de $l+1$ letras.

- $C_l$ solo puede servirse por (i). Entonces $C_l\preceq B_l$.
- $C_{l+1}$ solo puede servirse por (ii). Entonces $B_{l+2}\preceq C_{l+1}\cup\{n\}$.

Lo mismo vale para una pareja de $E$ en los lugares $l+1$ y $l+2$. Si $B_l$ existe, $B_l\preceq E_l$. Si $B_{l+1}$ existe, $E_{l+2}\preceq B_{l+1}\cup\{g\}$.

*Paso 1: en $B$, la letra $y$ va entre las dos parejas.* En $B$, la letra $y$ es suelta. Las letras $a$, $b$, $m$ y $n$ están en las dos parejas. Supongamos que $y$ va antes de las dos. Sea $l$ la cantidad de letras anteriores a la primera pareja.

- El núcleo de $B_l$ es $\{y\}$. Por $C_l\preceq B_l$ en el umbral $a$, $C_l$ no tiene a $a$, $b$ ni $m$.
- $B_{l+2}$ tiene tres letras del núcleo. En el umbral $y$, $C_{l+1}\cup\{n\}$ tiene al menos tres. Entonces $C_{l+1}$ tiene al menos dos.
- Luego $C_l$ tiene al menos una letra del núcleo. Esa letra es $y$.
- Entonces $y$ va en $C$ antes que $a$, $b$ y $m$. Contradice la hipótesis.

Si $y$ va después de las dos parejas, invertimos $C$, $B$ y $E$. La forma simétrica conserva la cadena. La hipótesis sobre $C$ es simétrica.

*Paso 2: la segunda pareja de $E$ ocupa los lugares $r$ y $r+1$.* Sea $r$ el lugar de $y$ en $B$. Existen $B_{r-1}$ y $B_r$. Tienen 2 y 3 letras del núcleo. Antes de la primera pareja de $B$ no hay letras del núcleo.

Las parejas de $E$ empiezan después de $l_1<l_2<l_3$ letras. Las seis letras de esas parejas son del núcleo. Las sueltas de $E$ no lo son. La regla da, en el umbral $y$, si el prefijo existe:

- $B_{l_1+1}$ tiene al menos una letra del núcleo;
- $B_{l_2}$ tiene a lo sumo dos, y $B_{l_2+1}$ al menos tres;
- $B_{l_3}$ tiene a lo sumo cuatro.

Supongamos $l_2\ge r$. $B_{l_2}$ contendría a $B_r$, con tres letras del núcleo. Entonces $B_{l_2}$ no existe. Luego $l_2$ corta la segunda pareja de $B$. Después de esa pareja existen todos los prefijos. Vale $l_3\ge l_2+2$. Entonces $B_{l_3}$ existe y tiene cinco letras del núcleo. Es una contradicción.

Supongamos $l_2\le r-2$. $B_{l_2+1}$ estaría dentro de $B_{r-1}$, con a lo sumo dos. Entonces $B_{l_2+1}$ no existe. Luego la primera pareja de $B$ ocupa los lugares $l_2+1$ y $l_2+2$. Vale $l_1+1\le l_2-1$. Entonces $B_{l_1+1}$ existe y no tiene letras del núcleo. Es una contradicción. Luego $l_2=r-1$.

*Paso 3.* Sea $P_1$ la primera pareja de $B$. Tiene exactamente una de $m$ y $n$. Sean $Q_1$ y $Q_2$ las dos primeras parejas de $E$.

- Vale $B_{r-1}\preceq E_{r-1}$. En el umbral $a$, $P_1$ tiene dos letras. Entonces $Q_1$ no contiene a $y$.
- En el umbral $m$, $P_1$ tiene una letra. Entonces $Q_1$ tiene una letra de peso $m$ o más: $m$, $n$ o $g$. $Q_1$ no es $\{y,g\}$. Luego $Q_1=\{m,n\}$.
- Vale $E_{r+1}\preceq B_r\cup\{g\}$. En el umbral $a$, el lado derecho tiene tres letras: $P_1$ y $g$. El lado izquierdo tiene $m$, $n$ y las de $Q_2$ que pesan $a$ o más. Entonces $Q_2=\{y,g\}$.
- En el umbral $m$, el lado izquierdo tiene $m$, $n$ y $g$. El derecho tiene dos: una de $P_1$ y $g$. Es una contradicción. $\square$

*Control (parte 5).* Con $c$ de 6 a 9, las fallas de esas dos ventanas son exactamente las listas del enunciado. Son $(c-2)!/2$: 12, 60, 360 y 2520. La vuelta es un dato para esos $c$.

*Lectura.* Las letras más livianas que $y$ son $c-6$ genéricas. Entonces un lema de dos pasos no descarta este caso, para ningún $c$.

*Antecedente.* Es el análogo de la Proposición I de la decimonovena nota, §3. Ahí el medio tiene una sola pareja.

**Otras ventanas (dato; parte 7).** Tomamos las 11 ventanas finales con falla de $c=6$. Agregamos 1, 2 o 3 genéricas en un mismo hueco de peso.

- Si las genéricas pesan menos que toda letra de $L$, las 11 ventanas conservan fallas con $c$ de 7 a 9.
- Si pesan más que toda letra de $L$, ninguna conserva fallas.
- En los huecos intermedios 1, 2 y 3 conservan fallas 11, 6 y 5 de las 11 ventanas.

## 5. Un primer prefijo malo

**Consecuencia Z (depende de los Lemas K, K′ y Q).** Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente tres ternas y que $c-1$ cierra exactamente dos. Sea $L$ el conjunto de los puntos menores que $c-2$ de esas cinco ternas. Sea $\mu$ el punto más pesado, sin contar $c-1$, de las dos ternas que cierra $c-1$.

1. *Ternas de $c-1$ no separadas.*
   - Con $|L|\le8$, todo punto $z\le c-3$ de las ternas de la cima pesa a lo sumo $\mu$.
   - Con $|L|\le9$, ninguna terna de la cima tiene sus otros dos puntos más pesados que $\mu$. En particular, si $c-2$ no está en las ternas de $c-1$, la terna $\{c-2,c-1,c\}$ no está en $M$.
   - Con $|L|\le8$, algún punto está en una terna de $c-1$ y en una de la cima, sin contar $c-1$ ni $c$.
   - Con $|L|\le8$, ninguna terna de $c-1$ tiene sus otros dos puntos más livianos que todos los de las ternas de la cima, sin contar $c$.
   - Con $|L|\le8$ y $c-2$ fuera de las ternas de $c-1$: en la última disposición de toda pila del prefijo $0,\dots,c-2$, las dos parejas de $W_{c-1}$ no van una antes que la otra.
2. *Ternas de $c-1$ separadas, con $|L|\le6$.* Vale una de dos cosas:
   - la cima tiene a lo sumo un par de parejas separadas y no vale (b);
   - toda pila del prefijo $0,\dots,c-2$ termina en la excepción.

*Prueba.* $M$ es un sistema de ternas. Entonces sus palabras son compatibles. Las parejas de $W_{c-1}$ son las ternas que cierra $c-1$. El prefijo $0,\dots,c-2$ es un prefijo propio de $M$. Es bueno. Toda pila suya termina en una $C$ de $W_{c-2}$. Si falla un punto, uno de los lemas da $C\to B\to E$. La pila con $B$ y $E$ es una pila de $M$. Es una contradicción. $\square$

*Lugar entre los resultados previos.* Según un dato de revisor, $W_{c-2}$ tiene alguna pareja en este caso: es la «Consecuencia 10 reforzada» de la [revisión de Tres pasos](REVISION_TRES_PASOS_DOS_PAREJAS.md), §6.1. La Consecuencia Z no lo usa. Los seis sistemas malos mínimos de 7 puntos tienen la cima en tres ternas, y el punto 5 cierra dos (Tres pasos con dos parejas, §6). Entonces este caso aparece con $c=6$. Ahí $|L|\le4$.

*Qué falta.* La cota de la decimoctava nota da $|L|\le10$. El punto 1 no cubre $|L|=10$. Con $|L|=9$ cubre solo la condición (b). El punto 2 no cubre $|L|$ de 7 a 10.

## 6. Tres pasos

Estado: dato. Las cuatro palabras $W_{c-3},\dots,W_c$ son compatibles. Las ventanas no son finales. $D$ y $C$ pueden tener parejas. Una *excepción* es una $D$ con alguna continuación que es falla, y sin cadena hasta $W_c$.

| $c$ | ventanas | parejas de $W_{c-2}$ | fallas $C$ | $D$ con una continuación falla | excepciones |
|---|---|---|---|---|---|
| 6 | todas: 30 | 0 | 140 | 82 | 0 |
| 6 | | 1 | 38 | 76 | 28 |
| 7 | todas: 1350 | 0 | 3204 | 4454 | 0 |
| 7 | | 1 | 1404 | 7892 | 0 |
| 8 | medio no separado, con falla: 228 | 0 | 18 818 | 46 410 | 0 |
| 8 | | 1 | 2560 | 25 640 | 0 |
| 8 | | 2 | 12 | 400 | 0 |
| 8 | medio separado, muestra: 493 | 0 | 2488 | 7788 | 0 |
| 8 | | 1 | 2554 | 44 338 | 0 |
| 8 | | 2 | 32 | 1840 | 0 |

- Con $c=7$ no hay fallas con dos parejas en $W_{c-2}$.
- Con $c=8$ hay fallas con dos parejas, y ninguna con tres.
- *Alcance de $c=8$.* Con medio no separado, el control recorre las ventanas con alguna lista cerrada. Por la herencia, las demás no tienen $C$ cerrada. Con medio separado es una muestra fija. El generador `mt19937` usa la semilla 7. Una ventana entra si el número sorteado es múltiplo de 12. Entra con probabilidad cercana a 1/12. El registro da la regla.
- *Las 28 excepciones.* Tienen una pareja en $W_4$, medio separado y cima cruzada. El medio contiene $\{3,4\}$. El registro las lista.

*Antecedentes.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §7 (b), ya trata este caso con $c=6$. Su ejemplo es $W_5=\{0,2\}\{3,4\}$ y $W_6=\{0,3\}\{1,5\}\{2,4\}$. Esa ventana tiene 8 de las 28 excepciones. La [revisión de Tres pasos con una pareja abajo](REVISION_TRES_PASOS_UNA_PAREJA.md), §4.4, halló $D$ sin cadena de tres pasos con $c=6$. Contó 28 en sistemas. Su ejemplo es $D=1\,0\,2$, $W_4=\{1,2\}$, $W_5=\{0,1\}\{3,4\}$, $W_6=\{0,4\}\{1,3\}\{2,5\}$. Es una de nuestras 28. Esa revisión no halló ninguna con $c=7$ ni con $c=8$, con tres parejas en $W_c$. Lo nuevo acá es solo el desglose por parejas de $W_{c-2}$ y por separación del medio.

## 7. Intentos fallidos

- *«El Lema Q vale sin cota.»* Falso con $c=10$. Hay 24 ventanas finales con fallas: 5184 listas. De ellas, 4416 están fuera de la excepción, en 12 ventanas (parte 11). Ejemplo: $W_9=\{0,6\}\{7,8\}$, $W_{10}=\{0,1\}\{2,3\}\{4,5\}$ y $C=1\,2\,7\,0\,3\,4\,5\,6$. Las tres parejas de la cima están separadas dos a dos. La letra 7 va antes que 0: $C$ está fuera de la excepción. La fuerza bruta literal da 12 continuaciones de $C$, y ninguna sigue (parte 6).
- *«Con medio separado y dos pares separados en la cima, o con (b), no hay fallas.»* Vale con $c\le9$, también sin la excepción. Falla con $c=10$. Ejemplo con (b): $W_9=\{0,4\}\{5,6\}$, $W_{10}=\{0,1\}\{2,3\}\{7,8\}$ y $C=0\,2\,5\,6\,3\,4\,1\,7$. Esta $C$ está en la excepción y tiene 4 continuaciones. Ninguna sigue (parte 6). El ejemplo no es nuevo. Es la $C$ de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, con $\{7,8\}$ agregada a la cima. [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6, ya da sus cuatro continuaciones. [El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md), §7, repite el ejemplo. La otra $C$ de Once puntos, §7, es $1\,2\,5\,6\,3\,4\,0\,7$ con $\{1,4\}\{5,6\}$. Reaparece en cinco ventanas de la parte 3. Once puntos, §7, dice además que la excepción del Lema P no es exacta.
- *«Con medio separado y cima no cruzada no hay fallas.»* Vale con $c\le8$. Es falso con $c=9$: 12 ventanas con un solo par separado en la cima.
- *«La Proposición I vale con otra pareja en el medio.»* Sea $W_{c-1}=\{a,b\}\{c-3,c-2\}$ y $W_c=\{w,c-3\}\{x,c-2\}\{y,c-1\}$. Con $c=6$, toda lista con $c-3$ al final es una falla. Con $c=7$ no: de 1728 listas, 960 tienen cadena (parte 9).
- *Lectura.* Las dos primeras hipótesis valían hasta $c=8$ o $c=9$. Una base chica engaña en este caso.

## 8. Qué dice y qué no dice

- No descarta la cima en tres ternas. No descarta dos ternas cerradas por $c-1$.
- No da enunciados con tres ternas cerradas por $c-1$: solo cuentas.
- No trata $|L|$ de 9 a 10 en general, ni $|L|$ de 7 a 10 con medio separado.
- No prueba la cima llena, M0 ni T3-D.
- No usa la Hipótesis U.
- No prueba la conjetura de Stanley ni la Conjetura A.

**De qué depende.**

| Resultado | Dónde se usa | Estado |
|---|---|---|
| Lema P (Once puntos, §7) | §1, §3, §4 | a mano, con revisión por IA |
| Lema H y su Corolario (Tres pasos con dos parejas, §2) | §3 | a mano, con revisión por IA |
| Lema de reducción (decimoctava nota, §5.1) | §3 | a mano, con revisión por IA |
| Herencia (decimonovena nota, §1) | §3 (Lema Q), §6 | a mano, con revisión por IA |
| Forma simétrica (puente, §3) | §4 | a mano, con revisión por IA |
| Proposición J | §4 | a mano, con revisión por IA |
| Lemas K, K′ y Q | §5 | reducción a mano, base por cómputo, con revisión por IA |
| Consecuencia Z | resultado final | a mano sobre K, K′ y Q, con revisión por IA |
| Datos de los §§2, 4, 6 y 7 | ningún enunciado | cómputo, con revisión por IA, salvo las filas de $c=8$ del §6 |

## 9. Programas

- [control_medio_doble.cpp](control_medio_doble.cpp). Un solo archivo, sin dependencias.
- Compilar: `clang++ -O2 -std=c++17 -o control_medio_doble control_medio_doble.cpp`.
- Correr: `./control_medio_doble` hace las partes 1 a 9. Acepta también una lista de partes, de 1 a 11. Ejemplo: `./control_medio_doble 3 10`.
- [medio_doble.log](medio_doble.log). Es la salida de una sola orden, con la versión publicada: `./control_medio_doble 1 2 3 4 5 6 7 8 9 10 11`. El registro empieza con la orden de compilación.
- *Comparación con una versión anterior.* Una versión anterior corrió todas las partes. La versión publicada agrega la parte 11, el segundo ejemplo de la parte 6 y la línea con la regla de la muestra de la parte 8. Comparamos las dos salidas con `diff`, sin las líneas de tiempo. Las partes 1 a 5, 7, 9, 10 y 11 dan la misma salida. Las partes 6 y 8 difieren solo en esas líneas agregadas.
- *Tiempo de procesador.* La orden usó 3033 s, con 4 hilos. La parte 3 usó 1827 s y la parte 10, 1183 s. La versión anterior usó 1492 s y 843 s en esas partes, en la misma máquina. Las cifras no cambiaron: solo el tiempo.

*Autopruebas.*

- Parte 1: bases de S₃ (60 ventanas, 14 760 listas), de S₃′ (2358 ventanas) y del caso cruzado (1572 ventanas, 20 con cerradas, 1808 listas). Coinciden con la decimoctava nota.
- Parte 2: compara la búsqueda con la definición literal, con $c\le7$. Mira toda $W_{c-2}$ y toda disposición, con y sin parejas. Mira también las cuentas con poda. No hay discrepancias.

*Cómo decide.* La búsqueda lee $C$ letra a letra y guarda los pares de prefijos posibles de $B$ y de $E$. Dos podas aceleran la cuenta. Una busca una estrategia que gane para todo resto de $C$. La otra busca cadenas con prefijos cercanos. Las dos solo descartan listas con cadena. «Sin cadena» sale siempre de la búsqueda completa.

## 10. Revisión

La revisión es de Claude Opus 5.5, otra instancia de IA. Está en [REVISION_TRES_TERNAS_DOS_EN_EL_MEDIO.md](REVISION_TRES_TERNAS_DOS_EN_EL_MEDIO.md). Su programa está en [revision_tres_ternas_dos_en_el_medio](revision_tres_ternas_dos_en_el_medio/).

- *Veredicto.* No halló errores graves ni contraejemplos. A su juicio, las pruebas a mano cierran.
- *Qué rehízo por cómputo.* Las partes 1, 3 a 7, 10 y 11, y las partes 8 y 9 con $c\le7$, con un programa propio. Sus cifras coinciden.
- *Qué no cubrió.* Las filas de $c=8$ del §6. La fuerza bruta literal completa con $c\ge9$. Las pruebas de los resultados citados.
- *Independencia.* Escribió su programa desde el texto. Abrió el registro y parte del control al final. No corrió el control. El autor y el revisor son modelos de la misma empresa: sus errores pueden coincidir.

| Hallazgo | Resumen | Estado |
|---|---|---|
| H1 (medio) | El Resumen del Lema K′ omitía «$n$ fuera del medio» y $|L|\le8$. | aplicado: Resumen y §3, con un ejemplo de la Proposición J |
| H2 (medio) | Las partes 3 y 10 venían de una versión no publicada. | aplicado: registro rehecho con la versión publicada; `diff` en el §9 |
| H3 (medio) | Faltaban cuatro antecedentes. | aplicado: §2, §6 y §7 |
| H4 (menor) | Una frase falsa en «Por qué contamos fallas». | aplicado: §1 |
| H5 (menor) | «Qué falta» exageraba lo que cubre (b). | aplicado: §5 |
| H6 (menor) | «Otras ventanas» resumía mal los huecos. | aplicado: §4, con 11, 6 y 5 |
| H7 (menor) | Redacción de los Pasos 2 y 3 de la Proposición J. | aplicado: §4 |
| H8 (menor) | «Condiciones de peso» y la fila de la herencia. | aplicado: Resumen y §8 |
| H9 (menor) | El aviso de homónimos nombraba N y M. | aplicado: §1 |
| H10 (menor) | Regla de la muestra, compilación y lista de partes. | aplicado: §6, §9, registro y control |

Ningún humano revisó este texto.
