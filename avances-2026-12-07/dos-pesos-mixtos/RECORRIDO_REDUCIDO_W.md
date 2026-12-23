# El recorrido reducido de la Pregunta W

*23 de diciembre de 2026. Claude Opus (Anthropic), con edición de Claude Fable 5.2, a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.*

Esta nota sigue a [El paso abstracto por clases de peso](PASO_POR_CLASES.md), §7. Usa su modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

## Alcance

- El resultado es condicional. Depende de la Hipótesis U.
- U es candidata. Su prueba está en [Dos parejas en el origen](DOS_PAREJAS.md), Corolario D2.
- Una [auditoría](AUDITORIA_HIPOTESIS_U.md) no halló huecos en la cadena de U. Ningún humano la revisó.
- El resultado es asistido por cómputo. Una revisión independiente repitió el recorrido con programas propios: §7.

## Resumen

- **Proposición RW (§2; a mano, sobre resultados citados).** Supongamos U. Una falla de tipo L con dos parejas abajo da una falla, quizás la misma, con a lo sumo tres letras genéricas y $c\le 17$.
- **Recorrido (§3 y §4; cómputo).** El programa genera 206 870 056 candidatas. Todas tienen cadena. Ninguna es una falla.
- **Teorema RW (§5; condicional).** Supongamos U. Una falla de tipo L tiene a lo sumo una pareja en $W_{c-2}$.
- **Consecuencias (§5; condicionales).** Con U, la Pregunta W tiene respuesta afirmativa. Con U, el cuadro del [relevo](CONTINUAR_22.md) queda descartado.

## 1. Marco y definiciones

Las palabras son abstractas. Cada definición sale de una nota anterior.

| Concepto | Qué dice | Cita |
|---|---|---|
| Ventana | $C$ es una disposición de $W_{c-2}$, $B$ una de $W_{c-1}$ y $E$ una de $W_c$. Las letras nuevas son $n=c-2$ y $g=c-1$. | [Esqueleto](CRITERIO_DEL_ESQUELETO.md), §1 |
| (K1) y (K2) | $W_c$ tiene exactamente las parejas $\{u,v\}$ y $\{x,y\}$, con $u<v<x<y\le c-4$. $W_{c-1}$ tiene exactamente dos parejas, cada una con una letra más pesada que $y$. | Esqueleto, §1 |
| Tipo L | $n$ es suelta en $W_{c-1}$. Las parejas de $W_{c-1}$ son $\{p,h\}$ y $\{r,r'\}$, con $p<h<r<r'$. | Esqueleto, §1; [Parejas del tipo L](PAREJAS_TIPO_L.md), §1 |
| Cadena | $C$ tiene cadena si hay $C\to B\to E$. | Esqueleto, §1 |
| Cerrada | $C$ es cerrada si no tiene cadena. | Esqueleto, §1 |
| Falla de dos pasos | Es una cerrada con alguna continuación. | Esqueleto, §1 |
| Letra genérica | Es una letra $z\le c-3$, suelta en $W_{c-2}$, en $W_{c-1}$ y en $W_c$. | Esqueleto, §1 |
| Letra especial | En una ventana de tipo L es $u$, $v$, $x$, $y$, $p$, $h$, $r$ o $r'$. Son siete u ocho letras. | Parejas del tipo L, §1 |
| Régimen | $r$ y $r'$ están estrictamente entre $p$ y $h$. | Parejas del tipo L, §1 |
| Caso final | $W_{c-2}$ no tiene letras genéricas. Con dos parejas vale $9\le c\le 14$. | Parejas del tipo L, §1 |
| Cerrada final | Es una cerrada en un caso final. En esta nota tiene exactamente dos parejas. | Nombre de esta nota |
| Paso abstracto | Un origen $S$, un destino con las parejas $\{a,b\}$ y $\{e,f\}$, y $a<b<e<f$. | [Paso por clases](PASO_POR_CLASES.md), §1 |
| Letra de más | Es una letra de $S$ distinta de $a$, $b$, $e$ y $f$. $k$ es su cantidad. | Paso por clases, §1 |
| Reducción y caso mínimo | Una reducción parte una pareja o quita una letra suelta de más. Un caso mínimo tiene continuación, y ninguna reducción suya la tiene. | Paso por clases, §1 |
| Palabra mínima | Es la palabra de clases de un caso mínimo. | Paso por clases, §1 y §5 |
| Separadas | Las parejas $\{a_1,b_1\}$ y $\{a_2,b_2\}$ de $W_{c-2}$, con $b_1<b_2$, cumplen $b_1<a_2$. | [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md), §1 |

*El paso $C\to B$.* En una ventana de tipo L es un paso abstracto. Ponemos $S=C$ y $(a,b,e,f)=(p,h,r,r')$. La letra nueva es $n$.

*Una precaución.* Las letras $u$, $v$, $x$ e $y$ son especiales en la ventana. En el paso $C\to B$ son letras de más, salvo que una sea $p$.

**Resultados que usamos.**

- **Hipótesis U.** Todo caso mínimo tiene $k\le 4$. Cita: [relevo](CONTINUAR_22.md), «Tipo L: el problema de un paso», y Paso por clases, §5.
- **Teorema U₀.** Todo caso mínimo sin parejas tiene $k\le 3$. Es asistido por cómputo. Cita: [Forma normal](FORMA_NORMAL.md), §8.
- **Lema D.** Quitar una letra genérica de una cerrada da una cerrada. La ventana pierde esa letra. Cita: [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md), §6.
- **Lema H.** Una letra suelta agregada en un lugar cualquiera del origen conserva «tiene continuación». La letra pesa menos que la letra nueva. Cita: [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §2.
- **Hecho 3.** Sea $C'$ la disposición $C$ con una pareja partida. Toda continuación de $C'$ es una continuación de $C$. Cita: Dos parejas en el medio, §6.
- **Proposición R.** Partir parejas de $C$ y quitar letras genéricas conserva «cerrada». También se conservan (K1), (K2) y el tipo. Cita: Esqueleto, §2.
- **Teorema del esqueleto.** Una cerrada de tipo L está en el régimen. Cita: Esqueleto, §3.
- **Teoremas L1, L2 y L3.** Una cerrada de tipo L tiene a lo sumo dos parejas. Los teoremas dan la forma de esas parejas. Cita: Parejas del tipo L, §2 a §4.
- **Consecuencia 23.** En el cuadro, las dos parejas de $W_{c-2}$ están separadas. Cita: Tres pasos en el tipo L, §6.

El Teorema del esqueleto, L1 y L2 son asistidos por cómputo. L3 sale de L2 a mano.

## 2. La reducción

**Proposición RW.** Supongamos la Hipótesis U. Sea una ventana de tipo L con (K1) y (K2). Sea $C$ una falla de dos pasos con dos parejas o más en $W_{c-2}$. Entonces hay una ventana de tipo L con (K1) y (K2), quizás la misma. Su cima es $c'\le 17$. En ella hay una falla de dos pasos $C'$ que cumple:

1. $C'$ tiene exactamente dos parejas;
2. $C'$ tiene $g$ letras genéricas, con $0\le g\le 3$;
3. $C'$ sin sus letras genéricas es una cerrada final;
4. $C'$ contiene un caso mínimo $C_0$ del paso $C'\to W_{c'-1}$. Toda letra genérica de $C'$ está en $C_0$.

Si las parejas de $C$ están separadas, las de $C'$ también.

En el punto 4, «contiene» quiere decir: $C_0$ sale de $C'$ por reducciones.

*Prueba.*

**Paso 1. Las parejas y el régimen (no usa U).** $C$ es cerrada. Por el Teorema L3 tiene exactamente dos parejas. Por el Teorema del esqueleto está en el régimen. Ninguna pareja de $C$ es $\{p,h\}$ ni $\{r,r'\}$. La primera deja vacío el régimen. La segunda no cumple (a) ni (b): Teorema L1. Entonces $C$ es un origen válido del paso abstracto.

**Paso 2. El caso mínimo (no usa U).** $C$ tiene continuación. Aplicamos reducciones mientras alguna conserve «tiene continuación». Cada reducción baja la cantidad de letras o la de parejas. El proceso termina en un caso mínimo $C_0$. Las reducciones no quitan $p$, $h$, $r$ ni $r'$. Tampoco cambian el orden de los bloques. Entonces $C_0$ está en el régimen, con la misma orientación que $C$.

**Paso 3. La definición de $C'$ (no usa U).** Sea $M$ el conjunto de estas letras de $C$: las especiales, las de sus dos parejas y las de $C_0$. Sea $C'$ la disposición $C$ restringida a $M$. Toda letra fuera de $M$ es genérica en la ventana de $C$. Quitamos esas letras de las tres palabras. $C'$ conserva las dos parejas de $C$: vale el punto 1.

**Paso 4. $C'$ es cerrada (no usa U).** Aplicamos el Lema D una vez por cada letra quitada. La Proposición R conserva (K1), (K2) y el tipo.

**Paso 5. $C'$ tiene continuación (no usa U).** Sea $C''$ la disposición $C'$ con algunas parejas partidas. Partimos las parejas de $C$ que el Paso 2 partió, en el mismo orden de letras.

- Una reducción quita solo letras sueltas. Una letra de una pareja sale después de partir esa pareja. Entonces toda letra de $C''$ que no está en $C_0$ es suelta en $C''$.
- $C_0$ sale de $C''$ al quitar letras sueltas. $C''$ sale de $C_0$ al insertar esas letras, una por vez.
- Cada letra insertada es suelta en $W_{c-1}$: no es $p$, $h$, $r$ ni $r'$. Además pesa menos que $n$.
- $C_0$ tiene continuación. El Lema H la conserva en cada inserción. Entonces $C''$ tiene continuación.
- Por el Hecho 3, esa continuación también continúa a $C'$.

$C'$ es cerrada y tiene continuación: es una falla de dos pasos.

**Paso 6. Las genéricas (no usa U).** Sea $z$ una letra genérica de $C'$. No es especial ni está en una pareja de $C$. Está en $M$, así que está en $C_0$. Vale el punto 4: las reducciones de $C$ a $C_0$, sin las que quitan letras fuera de $M$, llevan $C'$ a $C_0$.

**Paso 7. La cota (usa U y el Teorema U₀).** Una reducción nunca crea una pareja. Entonces toda pareja de $C_0$ es una pareja de $C$. Ninguna de sus letras es genérica. Además $g$ cuenta solo una parte de las letras de más de $C_0$: también son letras de más $u$, $v$, $x$, $y$ y las letras de parejas partidas. Eso solo baja $g$. Hay dos casos.

- *$C_0$ no tiene parejas.* El Teorema U₀ da $k\le 3$. Toda genérica es una letra de más. Entonces $g\le 3$. Este caso no usa U.
- *$C_0$ tiene alguna pareja $Q$.* U da $k\le 4$. En el régimen, dos letras de $\{p,h,r,r'\}$ no comparten bloque, salvo $r$ y $r'$. La pareja $\{r,r'\}$ está excluida por el Paso 1. Entonces $Q$ tiene al menos una letra de más. Esa letra no es genérica. Entonces $g\le 4-1=3$.

**Paso 8. La cerrada final (no usa U).** Sea $F$ la disposición $C'$ sin sus letras genéricas. Por la Proposición R, $F$ es cerrada. Toda letra de $F$ es especial o está en una de las dos parejas. Es un caso final. Vale el punto 3.

**Paso 9. La cima (usa el Paso 7).** $C'$ tiene $c'-2$ letras. Son a lo sumo ocho especiales, cuatro de las parejas y tres genéricas. Entonces $c'\le 17$.

**Paso 10. Separadas (no usa U).** Quitar letras conserva el orden de peso. Entonces $b_1<a_2$ se conserva. $\blacksquare$

*De dónde sale la cota.* La cota no usa la lista de palabras mínimas. La prueba candidata de U tiene tres piezas: el Teorema U₀, el Teorema U₁ y el Corolario D1. Con ellas el Paso 7 se lee así. Por D1, $C_0$ tiene a lo sumo una pareja. Sin parejas, U₀ da $k\le 3$. Con una pareja, U₁ da $k\le 4$, y la pareja tiene al menos una letra de más.

*Qué mejora.* La décima nota, §7, daba a lo sumo cuatro genéricas y $c\le 18$. El argumento de base es el mismo.

**Un lado alcanza (a mano).** La inversa de una transición es una transición: [puente](DOMINANCIA_DE_UN_LADO.md), §3. La ventana no cambia: tiene las mismas palabras. Invertir $C$, $B$ y $E$ conserva «tiene continuación» y «tiene cadena». Entonces conserva «falla de dos pasos». La inversión cambia «$p$ anterior a $h$» por «$h$ anterior a $p$». Conserva las parejas, sus pesos y las letras genéricas. La inversa de un caso mínimo es un caso mínimo: [Una pareja](UNA_PAREJA.md), §2, Corolario R. Entonces alcanza con recorrer las $C'$ con $p$ anterior a $h$.

## 3. El recorrido

**La lista de palabras mínimas (usa U).** El programa usa 298 palabras mínimas. Son las del régimen con $a$ anterior a $b$ y $1\le k\le 4$.

- Salen del registro de la décima nota: [paso_por_clases.log](paso_por_clases.log). Son 36, 142, 112 y 8 con $k=1$ a 4.
- Ese recorrido tiene toda palabra del régimen con $k\le 4$ y hasta tres parejas. $C_0$ tiene a lo sumo dos.
- «Caso mínimo» depende solo de la palabra de clases: Corolario 1 de la décima nota, §2.
- Supongamos U. Sea $C_0$ con $k\ge 1$ y $p$ anterior a $h$. Entonces su palabra está en la lista.
- La duodécima nota y la auditoría llegan a las mismas 298 palabras.

**Las cerradas finales.** Las escribe el programa publicado [tipo_l.cpp](revision_parejas_tipo_l/tipo_l.cpp), del revisor de la octava nota.

- La orden es `./tipo_l CIMA 2 2 0 F LADO d`. Usamos `LADO` 2 con cima 11, 12 y 13. Usamos `LADO` 1 con cima 14.
- El programa evalúa las disposiciones del régimen cuyas dos parejas cumplen (a) o (b). El Teorema del esqueleto y el Teorema L1 dicen que ahí están todas las cerradas. Sin ese filtro, las cerradas finales están enumeradas hasta la cima 12. Con cima 13 y 14 la completitud de las listas depende de esos dos teoremas.
- Con cima 9 y 10 no hay cerradas finales: Parejas del tipo L, §3.
- Las listas no se suben. [LEEME.md](recorrido_w_datos/LEEME.md) da las órdenes, las cantidades y las sumas de control.

**El caso $g=0$.** Si $g=0$, $C'$ es una cerrada final con continuación. No hay ninguna: Parejas del tipo L, §3, última columna de la tabla. El programa recorre $g=1$, 2 y 3.

**Qué genera.** Toma cada cerrada final $F$ con $p$ anterior a $h$. Toma cada palabra mínima $w$ con $k\ge g$.

- Elige qué $g$ letras sueltas de más de $w$ son genéricas nuevas.
- Busca las demás letras de $w$ en $F$, en el orden de $w$ y con su clase. Una pareja de $w$ tiene que ser una pareja de $F$. Dos letras sueltas y seguidas de $w$ pueden ser una pareja de $F$, en cualquier orden.
- Pone cada genérica en todo lugar compatible con $w$. Le da todo peso de su clase. Entre genéricas prueba todos los órdenes de peso.
- Descarta las repetidas de una misma $F$. Llamamos *candidatas* a las que quedan.

**Por qué no falta ninguna $C'$.** Sea $C'$ una falla de la Proposición RW. Suponemos $p$ anterior a $h$ y $g\ge 1$. Por el punto 3, sin sus genéricas es una $F$ de la lista. Por el punto 4 contiene un $C_0$ que usa todas las genéricas. Entonces $C_0$ tiene $k\ge 1$, y su palabra está en la lista. El programa recorre esa $F$, esa palabra y esa elección de genéricas. Entonces genera $C'$.

**Qué decide.** El programa hace dos búsquedas completas en cada candidata. La primera decide si tiene continuación. La segunda decide si tiene cadena $C'\to B\to E$. Usa la definición literal de servir. No usa ningún lema de las notas para decidir.

**Por qué «todas con cadena» descarta las fallas.** Una falla es cerrada: no tiene cadena. Toda $C'$ de la Proposición RW con $g\ge 1$ es una candidata. Si toda candidata tiene cadena, no hay tal $C'$. Con el caso $g=0$, no hay ninguna $C'$. Entonces, con U, no existe la $C$ de la Proposición RW.

**Un control interno.** El Paso 5 vale para toda candidata: insertar letras en una palabra mínima da continuación. Entonces toda candidata debe tener continuación. El programa lo comprueba.

## 4. Datos

*Asistido por cómputo.* Registro: [recorrido_w.log](recorrido_w.log). Un solo lado. $c_F$ es la cima de la cerrada final, y $c'=c_F+g$.

| $c_F$ | $g$ | $c'$ | Cerradas finales | Candidatas | Con cadena | Fallas | Candidatas separadas | Fallas separadas |
|---|---|---|---|---|---|---|---|---|
| 11 | 1 | 12 | 288 | 10 496 | 10 496 | 0 | 0 | 0 |
| 11 | 2 | 13 | 288 | 57 224 | 57 224 | 0 | 0 | 0 |
| 11 | 3 | 14 | 288 | 56 784 | 56 784 | 0 | 0 | 0 |
| 12 | 1 | 13 | 5264 | 227 472 | 227 472 | 0 | 17 888 | 0 |
| 12 | 2 | 14 | 5264 | 1 615 912 | 1 615 912 | 0 | 140 416 | 0 |
| 12 | 3 | 15 | 5264 | 1 967 280 | 1 967 280 | 0 | 162 688 | 0 |
| 13 | 1 | 14 | 35 360 | 1 786 048 | 1 786 048 | 0 | 237 120 | 0 |
| 13 | 2 | 15 | 35 360 | 15 990 064 | 15 990 064 | 0 | 2 341 704 | 0 |
| 13 | 3 | 16 | 35 360 | 23 908 824 | 23 908 824 | 0 | 3 410 184 | 0 |
| 14 | 1 | 15 | 86 352 | 5 046 552 | 5 046 552 | 0 | 872 472 | 0 |
| 14 | 2 | 16 | 86 352 | 55 389 576 | 55 389 576 | 0 | 10 518 264 | 0 |
| 14 | 3 | 17 | 86 352 | 100 813 824 | 100 813 824 | 0 | 18 825 600 | 0 |
| | | **Total** | | **206 870 056** | **206 870 056** | **0** | **36 526 336** | **0** |

- Toda candidata tiene continuación, como pide el control interno.
- Con $c_F=11$ no hay parejas separadas. El registro no tiene esos renglones.
- Las cerradas finales separadas son 416, 4704 y 14 928 con $c_F=12$, 13 y 14.
- Costo: 5251 segundos de procesador todas, y 842 las separadas. Es la corrida del programa publicado.

*El registro.* Las corridas del registro son del programa publicado: las doce combinaciones con decisión, las nueve separadas y el control por inserción. Una versión anterior del programa, con otro formato, había dado las mismas cifras en las doce combinaciones. El revisor decidió además todas las candidatas con programas propios: §7.

**Control por inserción (modo `x`).** El modo `x` inserta $g$ genéricas en cada $F$. Prueba todo peso y todo lugar. Compara dos preguntas: «¿tiene continuación?» y «¿contiene una de las 298 palabras?». Aquí la palabra puede dejar genéricas sin usar.

| $c_F$ | $g$ | $c'$ | Cerradas finales | Inserciones | Con continuación | Diferencias | Fallas | Candidatas |
|---|---|---|---|---|---|---|---|---|
| 11 | 1 | 12 | 288 de 288 | 23 040 | 10 496 | 0 | 0 | 10 496 |
| 12 | 1 | 13 | 5264 de 5264 | 521 136 | 227 472 | 0 | 0 | 227 472 |
| 11 | 2 | 13 | 288 de 288 | 1 140 480 | 787 952 | 0 | 0 | 57 224 |
| 12 | 2 | 14 | 83 de 5264 | 493 020 | 329 176 | 0 | 0 | 26 018 |
| 11 | 3 | 14 | 23 de 288 | 3 643 200 | 2 982 225 | 0 | 0 | 4380 |

- La última columna cuenta las inserciones con una palabra que usa todas las genéricas. Coincide con la cantidad que da el generador, en las cinco filas.
- Las tres primeras filas son completas. Las dos últimas son muestras: una cerrada final de cada 64 y una de cada 13.
- El revisor de la octava nota contó lo mismo en los dos lados. Obtuvo 20 992, 454 944 y 1 575 904 inserciones con cadena. Son el doble de las tres primeras filas.
- Ese revisor recorrió además toda inserción con $c_F=13$ y $g=1$: 3 572 096 con cadena. Es el doble de 1 786 048.

*Límites de los controles.* El núcleo de la búsqueda viene de ese revisor. Entonces la coincidencia no es un cruce entre dos búsquedas independientes. El recorrido nunca mostró una falla. En la [revisión](REVISION_PAREJAS_TIPO_L.md) de la octava nota, el núcleo original halló las fallas con una pareja. El revisor de esta nota validó su decisor contra fallas conocidas: §7.

## 5. Qué dice y qué no dice

**Teorema RW (condicional; asistido por cómputo).** Supongamos la Hipótesis U. Sea una ventana de tipo L con (K1) y (K2), con cualquier cima $c$. Entonces ninguna falla de dos pasos tiene dos parejas o más en $W_{c-2}$.

*Prueba.* Sea $C$ una falla con dos parejas o más. La Proposición RW da $C'$. Por la inversión, suponemos $p$ anterior a $h$ en $C'$. Con $g=0$ contradice la tabla de la octava nota, §3. Con $1\le g\le 3$, $C'$ es una candidata: §3. Tiene cadena: §4. Contradice que es cerrada. $\blacksquare$

*Dicho de otro modo.* Con U, una cerrada de tipo L con dos parejas no tiene continuación.

**Corolario RW1 (la Pregunta W; condicional).** Supongamos U. Sea un sistema de ternas y sea $W_c$ con exactamente dos parejas. Entonces toda falla de dos pasos tiene a lo sumo una pareja en $W_{c-2}$.

*Prueba.* Sea $C$ una falla con dos parejas o más en $W_{c-2}$. Por la Consecuencia 22 de Parejas del tipo L, §4, la ventana es de tipo L. Por la prueba de esa consecuencia, cumple (K1) y (K2). Contradice el Teorema RW. $\blacksquare$

**Corolario RW2 (el cuadro; condicional).** Supongamos U. En el modelo de esta nota, ningún primer prefijo malo tiene la cima en exactamente dos ternas. Entonces la cima de un primer prefijo malo está en tres ternas o más.

*Prueba.* Supongamos la cima en exactamente dos ternas. Una pila del prefijo anterior termina en $C$, $B$, con $C$ una falla de dos pasos: Dos parejas en el medio, §5, Consecuencia 13. Además $W_{c-2}$ tiene dos parejas o más: [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md), §5, Consecuencia 15. Contradice el Corolario RW1. La cima está en dos ternas o más: [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §7, consecuencia 2 del Lema P. $\blacksquare$

*Para el cuadro alcanzan las separadas.* La Consecuencia 23 dice que en el cuadro las parejas están separadas. La Proposición RW lo conserva. Entonces el Corolario RW2 usa solo las 36 526 336 candidatas separadas y el caso $g=0$.

**De qué depende.**

- De la Hipótesis U, que es candidata. Es la única hipótesis del enunciado.
- De los resultados citados en el §1. Varios son asistidos por cómputo. Ninguno tiene revisión humana.
- De la inversión y del Corolario R, para recorrer un solo lado.
- Los corolarios usan además las Consecuencias 13, 15 y 22 y el Lema P. La Consecuencia 22 usa las Consecuencias 19 y 20 y el Lema U. El Lema U no es la Hipótesis U.
- De la lista de 298 palabras y de las listas de cerradas finales.
- Del programa de esta nota.

**Qué no dice.**

- No prueba la Hipótesis U.
- No responde la Pregunta W sin condiciones. No descarta el cuadro sin condiciones.
- No dice nada de las fallas con una pareja en $W_{c-2}$, ni de las fallas sin parejas. Existen.
- No trata tres parejas o más en $W_c$. Ahí la respuesta a la pregunta análoga es no: [relevo](CONTINUAR_22.md).
- Vale solo en este modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.
- No trata la cima llena, M0 ni T3-D.
- No prueba la conjetura de Stanley ni la Conjetura A.

## 6. Programas

- [control_recorrido_w.cpp](control_recorrido_w.cpp). Orden: `./control_recorrido_w LISTA G MODO [MOD RES] [sep] [p PALABRAS]`. El modo `c` cuenta, el modo `d` decide y el modo `x` es el control por inserción.
- [control_recorrido_w_nucleo.h](control_recorrido_w_nucleo.h). Las dos búsquedas. Es [el núcleo](revision_parejas_tipo_l/nucleo.h) del revisor de la octava nota, ampliado a 17 letras.
- [suma_recorrido_w.py](suma_recorrido_w.py). Suma las partes de cada combinación.
- [recorrido_w.log](recorrido_w.log). El registro sumado.
- [recorrido_w_datos](recorrido_w_datos/). La lista de 298 palabras y el [LEEME.md](recorrido_w_datos/LEEME.md) con las órdenes de las otras listas.

*Un ejemplo.* La combinación $c_F=12$, $g=2$, parte 0 de 4:

```sh
c++ -O2 -std=c++17 -o control_recorrido_w control_recorrido_w.cpp
./control_recorrido_w cerradas_c12.txt 2 d 4 0
```

## 7. Revisión

La revisión es de Claude Opus 5.6, otra instancia de IA. Está en [REVISION_RECORRIDO_REDUCIDO_W.md](REVISION_RECORRIDO_REDUCIDO_W.md), con sus programas en [revision_recorrido_reducido_w](revision_recorrido_reducido_w/). El revisor abrió el programa y el registro de esta nota recién al final.

- *Veredicto.* No halló errores graves, huecos ni contraejemplos. A su juicio la Proposición RW está probada, dadas las citas. El Teorema RW sale de ella, del caso $g=0$, de la inversión y del recorrido. Los corolarios salen de lo citado.
- *Hallazgos.* Uno medio y cinco menores. Ninguno cambia un enunciado. Están aplicados. El medio: el registro no respaldaba todo el §4. Ahora el registro es del programa publicado y tiene el control por inserción. Los menores: la lista «De qué depende»; «otra falla más chica» pasó a «una falla, quizás la misma»; un renglón del Paso 5; una aclaración del Paso 7; la completitud de las listas sin filtro, hasta la cima 12.
- *Qué rehízo por cómputo.* El recorrido entero, con generador y decisor propios: 206 870 056 candidatas y 36 526 336 separadas, sin fallas. Cada candidata tiene su $B$ y su $E$, comprobadas con la definición literal. Regeneró las cuatro listas de cerradas finales y las 298 palabras: coinciden.
- *El decisor ve fallas.* Su decisor halla las 112 fallas conocidas con $c=11$ y una pareja, y 2724 con $c=12$, una pareja y una genérica. Su generador, sobre cerradas con una sola pareja, también las halla.
- *Qué no cubrió.* La Hipótesis U, los Teoremas U₀ y U₁ y el Corolario D1. Las pruebas de las citas. Las cerradas finales sin filtro con cima 13 y 14. El otro lado: usó la inversión.

*Lo que la revisión no cambia.* El resultado es condicional. Depende de U, que es candidata. Ningún humano revisó este texto.
