# Revisión independiente de «Dos parejas en el origen»

*23 de diciembre de 2026. Claude Opus 5.6 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.*

Nota revisada: [DOS_PAREJAS.md](DOS_PAREJAS.md). Programas y registros: [revision_dos_parejas](revision_dos_parejas/).

## 1. Veredicto

- Rehíce a mano los Lemas S, Id y A⁺ y los siete pasos del Teorema D. No hallé huecos ni contraejemplos.
- A mi juicio, la prueba del Teorema D está completa, dadas las notas anteriores.
- El cómputo no halló fallas. El recorrido es completo hasta cinco letras de más.
- Doy seis hallazgos, todos menores. Ninguno toca la validez de la prueba.
- El resultado sigue siendo una candidata. Depende de una cadena sin revisión humana.

*De qué depende sin que yo lo haya revisado.* Leí esos enunciados. No rehíce sus pruebas.

- Lemas M y M′ y prueba de (R1), de `CONTINUACION_CANONICA.md`.
- Teorema L, Corolario L y Paso 1 del Lema L, de `PAREJA_LIVIANA.md`.
- Proposición G, Teorema P y lista de esquemas, de `VARIAS_PAREJAS.md`. El Teorema L los usa.
- Lema de inversión y Corolario R, de `UNA_PAREJA.md`.
- Lemas del puente, de `FORMA_NORMAL.md`.
- Para el Corolario D2, además: los Teoremas U₀ y U₁, asistidos por cómputo.

## 2. Hallazgos

**1 (menor). §2, Lema S, puntos 1 y 3: falta una hipótesis.**

- El punto 1 usa $W^*_{p-2}$. Hay solo $N-3$ letras sueltas.
- Con $p=N$, $W^*_{p-2}$ no está definido. El punto 1 no lo excluye.
- El punto 3 tiene el mismo problema con $\tau=N-2$.
- La prueba del Teorema D no se afecta: usa el Lema S con (M0) y (M0′).
- *Corrección.* Escribir «con $p\le N-1$» en el punto 1 y «con $\tau\le N-3$» en el punto 3.

**2 (menor). §5, Paso 4: el Paso 3 ya cubre ese caso.**

- *$T$ tiene a $a$ y $b$.* $A$ tiene a $e$ y $f$. Entonces $s_t(A)\ge 2$ con $t\le 5$.
- (M1′) falla en algún $t'$. Con $t'\ge 2$ pide $s_{t'}(A)\le 1$. Entonces $t'=1$, y vale (α).
- *$T$ tiene a $e$ y $f$.* $A$ tiene a $a$ y $b$.
- Con $t'=1$ vale $s_1(A)\le 2$: las letras de $A$ son $a$, $b$ y ceros.
- Con $t'=2,3$, $b$ cuenta. Las demás letras de $A$ tienen rango menor que $t'$.
- Con $t'=4,5$, ninguna letra de $A$ tiene rango al menos $t'$.
- En todos los casos, las letras de $A$ tienen rango menor que 5: $L_5(A)=p-2$.
- $Y^*_{p-1}$ tiene a $e$ y a $f$: $L_5(Y^*_{p-1})\le p-3$. Eso contradice $\mathrm{II}(p-2)$.
- Entonces el caso no aparece. El Teorema D no necesita el Lema Id.
- El Paso 4 es correcto. El Lema Id también. Es una simplificación.
- *Corrección.* Agregar una observación, o cambiar el Paso 4 por este argumento.
- §7 dice «El Paso 4 no aparece en ninguna corrida». Su hipótesis sí aparece, siempre junto con (α). Conviene decirlo: el programa mira antes el Paso 3.

**3 (menor). §5, Paso 7: el lugar de $g$ es siempre $p$.**

- En (δ), $A$ tiene una sola letra de rango al menos 3: es $\bar y'$. Entonces $L_3(A)=p-3$.
- Por $\mathrm{II}(p-2)$, $L_3(Y^*_{p-1})\ge p-3$.
- $Y^*_{p-1}$ tiene a $e$, a $f$ y $p-3$ letras sueltas. Todas las sueltas tienen rango menor que 3.
- $g$ está en $Y^*_p$. Entonces $x=g$.
- El caso «$m\le p-2$» se acorta: $Y'_{m+1}=Y^*_{m+1}$.
- *Corrección.* Opcional. El texto actual es correcto: cubre un caso que no aparece.

**4 (menor). §5, Paso 7: «Si $h_1\ge 3$» deja sin decir el otro caso.**

- $a$, $\bar y'$ y $z'$ están en $A$ y son anteriores a $Q_1$. Entonces $h_1-2\ge 3$.
- *Corrección.* Escribir «Vale $h_1\ge 5$: $a$, $\bar y'$ y $z'$ están antes de $Q_1$».

**5 (menor). §5, Paso 5: decir que $z'$ puede ser $g$.**

- «Si el rango de $z'$ es mayor que el de $y'$» incluye $z'=g$, de rango 9.
- El rango de $z'$ nunca es igual al de $y'$: uno es de letra suelta y el otro es especial.
- Las dos cosas hacen falta para «Es una letra de más de $S$».
- *Corrección.* Agregar las dos frases.

**6 (menor). §1 y §6: las listas de dependencias no son exactas.**

- §1 nombra la cuenta K1 completa. §5 no la cita: los Pasos 3 y 5 rehacen esa cuenta.
- §6, «De qué depende», omite la Proposición G, los Lemas del puente y el Lema de inversión.
- Omite además los lemas de esta nota.
- *Corrección.* Completar la lista de §6. Decir en §5 dónde se usa la cuenta K1, o quitarla de §1.

## 3. Qué rehíce a mano

*Lema S.* La tabla de $\varepsilon_t$ es correcta. $\varepsilon_t+L_t(\{e,f\})$ vale 4, 3, 3, 2, 2, 2, 2, 2, 2. Los dos «si y solo si» valen. El punto 2 usa bien (M0): es la primera desigualdad en $t=1$. Los puntos 3 y 4 salen por inversión: $A$ y $B$ cambian de papel.

*Lema Id.* El destino es válido. Los trechos tienen $\alpha-1$, 2, $\epsilon-\alpha-2$, 2 y $N-\epsilon-1$ letras, y al final va $g$. Los prefijos son los que dice la nota. Los casos $\alpha=1$, $\alpha'=\alpha+1$, $\epsilon=\alpha'+1$ y $\epsilon'=N$ no dan problemas. El caso inverso usa la misma prueba. La Consecuencia es correcta con una letra especial en una pareja: por eso pide la hipótesis con cada orden.

*Lema A⁺.* (M2′) y (M0′) valen. El conjunto $W$ tiene $\tau$ letras sueltas. Entonces $\tau\le N-3$. La frase sobre el Lema A es correcta: (A2) equivale a $L(W)\le L(T)$.

*Reducción.* El Teorema L dice lo que la nota usa. La inversión lleva H.K1.KP a KP.K1.H y H.K1.AI a AII.K1.H. Lleva $\{a,b\}$ del primer hueco al segundo. La Proposición G da una forma a todo origen con continuación.

*Notación.* Las propiedades salen de `VARIAS_PAREJAS.md`, §3 a §5. Con el hueco H, $a_2=h_2-1$. El centro K1 es el caso (c3) con $p'=p-2$. Entonces $b_1\le p-2$ y $p\le h_2-1$.

*Pasos 1 a 3.* Son correctos. En el Paso 2, $A$ y $T$ son disjuntos: la cuenta de cuatro especiales cubre todo par $(t,t')$. En el Paso 3, $E_t\le 1$ vale en los nueve umbrales. El modo I sirve al lugar $p-1$.

*Paso 4.* Es correcto. Ver el hallazgo 2.

*Paso 5.* La fórmula de $F$ es correcta. Los tres casos de $z'$ cubren todo, con $z'=g$ y con $\bar y=b$. La deducción de (δ) es correcta.

*Paso 6.* (M0), (M1) y (M2) valen para $Q_1$. El Lema M parte la otra pareja, que es $Q_c$.

*Paso 7.* Las dos cuentas en $t=1$ son correctas. El puente II desde 0 no toca los conjuntos desde el lugar $h_1-1$. $Y'$ tiene las letras de $Y^*$. Cada lugar de $S'$ queda servido como dice la nota. Los casos $c=p+2$ y $\ell=0$ no dan problemas. El caso $h_1=2$ no aparece. $g$ está siempre en el lugar $p$.

*Corolarios.* D1 sale del Corolario L y del Teorema D. D2 sale de D1 y del Corolario U₀₁. El texto los marca como candidatos.

*Alcance.* §8 y el párrafo del alcance no dicen de más. El título omite «con continuación». El párrafo del alcance lo aclara.

*Novedad.* Busqué los dos lemas con `grep` en los `.md` de la carpeta. No hallé antes el Lema Id ni el Lema S. Busqué por nombre y por frases: no es una búsqueda completa. La «Lectura de (M1)» de la nota anterior es una forma equivalente del punto 1 del Lema S.

## 4. Qué rehíce por cómputo

Escribí los programas desde el texto. No leí el programa del autor.

*Lemas.* Recorrido completo hasta cuatro letras de más. No hay fallas.

| Lema | Casos con cuatro letras de más | Al azar |
|---|---|---|
| S, punto 1 | 5 850 000 | 5 a 8 letras de más |
| S, punto 2 | 5 746 704 | 5 a 8 letras de más |
| S, punto 3 | 5 850 000 | 5 a 8 letras de más |
| S, punto 4 | 5 746 704 | 5 a 8 letras de más |
| Id | 350 000 sucesiones | 1 000 000 con cada cantidad, de 5 a 8 |

Un caso del Lema S es una sucesión con una pareja. Las otras parejas no cambian las cuentas. El Lema A⁺ lo miré con todo destino, no solo con continuaciones. Son 229 644 casos con dos letras de más, sin fallas.

*Teorema D, directo.* Cada origen con dos parejas y con continuación tiene una pareja partible.

| Letras de más | Con dos parejas | Con continuación | Sin pareja partible |
|---|---|---|---|
| 0 | 4 | 4 | 0 |
| 1 | 300 | 300 | 0 |
| 2 | 10 440 | 10 436 | 0 |
| 3 | 227 000 | 226 932 | 0 |
| 4 | 3 688 500 | 3 687 796 | 0 |
| 5 | 49 297 500 | 49 291 852 | 0 |

Con seis miré 187 203 orígenes en una muestra regular y 40 000 al azar. No hay fallas.

*Los pasos.* Miré todas las continuaciones con las propiedades de la Notación. Un caso puede contar en (α) y en (β) a la vez.

| Corrida | Situaciones | Sin (M1) ni (M1′) | Paso 3 | Paso 4 | $z'=0$ | $z'$ pesada | (δ) | Paso 6 | Paso 7 |
|---|---|---|---|---|---|---|---|---|---|
| completa, 3 | 933 510 | 1 044 | 792 | 56 | 168 | 448 | 28 | 28 | 0 |
| completa, 4 | 49 763 332 | 13 740 | 9 792 | 452 | 1 216 | 4 062 | 486 | 486 | 0 |
| completa, 5 | 2 218 255 645 | 151 660 | 114 512 | 2 040 | 7 768 | 30 640 | 4 984 | 4 960 | 24 |
| rangos 0 y 2, con $\{0,0\}$, 6 | 14 335 264 | 914 468 | 639 060 | 6 800 | 46 516 | 206 890 | 39 698 | 39 230 | 468 |

- En toda situación valen (M0), (M2), (M0′) y (M2′).
- Si vale (M1) o (M1′), $Q_1$ es partible.
- Si fallan las dos, $Q_c=\{0,0\}$ y vale (α) o (β).
- En los Pasos 3 y 5, la misma $Y^*$ continúa a $S'$.
- En el Paso 6, $Q_1$ cumple las tres condiciones del Lema M, y $Q_c$ es partible.
- En el Paso 7, $Y'$ es un destino y continúa a $S'$. Cada lugar usa el modo que dice la nota.
- «$z'$ pesada» fue siempre $z'=g$. Los otros valores no aparecieron.

*Una muestra con siete.* Miré una de cada 60 sucesiones de la familia de rangos 0 y 2. Dio 23 644 casos de (δ) y 613 del Paso 7, sin fallas.

*Los casos límite del Paso 7.* Aparecen $c=p+2$ y $c>p+2$. Aparecen $\ell=0$ y $\ell>0$. $g$ está siempre en el lugar $p$.

*Un caso del Paso 7.* $S=1,2,5,\{0,0\},\{0,0\},3,7$. $Y^*=0,0,0,0,\{5,7\},9,2,\{1,3\}$. Vale $p=7$ y $h_1=5$. $Y'=0,0,0,0,\{5,7\},2,9,\{1,3\}$ continúa a $S$ con la segunda pareja partida. $Y^*$ no la continúa.

*Comprobación literal.* [`literal.py`](revision_dos_parejas/literal.py) usa pesos y el orden de Gale. No comparte código con los otros programas. Da las mismas cifras del Teorema D hasta dos letras de más. Confirma tres casos del Paso 7.

*Controles.*

- Con una pareja hay orígenes sin pareja partible: 64, 1 692, 26 040 y 303 496. Son las cifras publicadas.
- Sin la hipótesis del Lema Id, 113 824 de 700 000 sucesiones no tienen continuación, con cuatro letras de más.
- Rompí a propósito el destino del Paso 7. El programa marcó los 24 casos: algún lugar no usa el modo de la nota. Ese destino roto igual continúa a $S'$.
- Las formas completas son 35 744 206 de KP.K1.H y 27 335 511 de AII.K1.H, con cuatro letras de más. Coinciden con la revisión anterior.

*Costo.* Fueron unos 20 minutos de procesador, estimados. Usé a lo sumo dos procesos.

## 5. Comparación con el registro del autor

Leí `dos_parejas.log` y §7 al final. No leí `control_dos_parejas.cpp`.

- *Orígenes con continuación.* Coinciden de cero a cuatro letras de más.
- *Formas.* Coinciden: 80, 12 703, 933 510 y 49 763 332.
- *Paso 1.* Coinciden (M1) y (M1′) en todas las corridas completas y en la familia.
- *Paso 3, Paso 6 y Paso 7.* Coinciden en las corridas completas y en la familia, con cinco y con seis.
- *Paso 5.* El autor cuenta solo las formas que no son (α). Mis cifras, sin ese solape, dan las suyas: 3 462, 32 164 y 235 710.
- *Lemas S e Id.* Las cifras no se comparan: el autor cuenta por origen y yo por sucesión.
- *Al azar.* Los sorteos son distintos.
- Mi recorrido completo con cinco letras de más no está en el registro del autor.

## 6. Qué no cubrí

- Las pruebas de las notas anteriores. La lista está en §1.
- Los Teoremas U₀ y U₁.
- El Teorema L por cómputo. La reducción por inversión la miré solo a mano.
- Un recorrido completo con seis letras de más o más.
- El Lema A⁺ por cómputo sobre todo destino, con tres letras de más o más.
- El programa del autor.
- La Pregunta W, la conjetura de Stanley y la Conjetura A.

Ningún humano revisó este texto.
