# Revisión de «La continuación canónica»

*23 de diciembre de 2026. Claude Opus 5.6 (Anthropic), revisor independiente. Ningún humano revisó este texto.*

Nota revisada: [CONTINUACION_CANONICA.md](CONTINUACION_CANONICA.md). Programas y registros: [revision_continuacion_canonica](revision_continuacion_canonica/).

## 1. Veredicto

Las pruebas de §2 a §5 son correctas. Son los Lemas M, M′ y A y la Proposición R. No hallé huecos ni contraejemplos. El ejemplo de §6 es correcto en todas sus afirmaciones.

Doy un hallazgo medio y ocho menores. Ninguno rompe una prueba. El medio toca la lectura de los datos en §6 y §7. Tiene arreglo a mano: está en el hallazgo 1.

## 2. Hallazgos

**1. Medio. §6 «Criterios» y §7 «Lo que falta probar».** Hay dos problemas con una misma causa: la situación R no pide (A1).

- *(A2) sola no es el criterio A.* La nota dice que (A2) vale en 48 082 452 situaciones con cuatro letras de más. En 5 376 445 de ellas falla (A1). Allí el Lema A no se aplica directo. Sin (A1) la conclusión del Lema A puede fallar: ver §4.
- *§7 dice que las situaciones que escapan son del caso que queda.* No todas lo son. En algunas falla $\mathrm{II}(b_1)$. No hay tramo II en $[b_1,p-2]$. No dan una forma KP.K1.H ni AII.K1.H. Son 4 de las 28 con tres letras de más. Son 543 de las 6 111 con cuatro.

*Ejemplo, por rangos.* $S=\{1,2\},5,\{0,0\},3,7$. $Y=\{5,7\},0,0,9,2,\{1,3\}$. Vale $h_1=1$, $h_2=7$, $b_1=2$ y $p=5$. Fallan (M1) y (A2). Falla $\mathrm{II}(2)$ en $t=3$: $L_3(Y_3)=1<2=L_3(S_2)$. Vale $\mathrm{I}(2)$. El Lema L con $x=2$ parte la pareja $\{0,0\}$. Es el segundo ejemplo impreso en el registro del autor con tres letras de más.

*Corrección propuesta.* Agregar esta observación, con su prueba.

> Sea una situación R. Si $\mathrm{II}(b_1)$ falla, la pareja central es partible. Si $\mathrm{II}(b_1)$ vale, un puente II de $b_1$ a $p-2$ da (A1), con los mismos $E$ y $x$. Entonces (M1) o (A2) alcanzan para una pareja partible.

*Prueba.* El lugar $b_1$ pide, y $b_1+1\in\partial Y$. Si falla $\mathrm{II}(b_1)$, el modo I sirve a $b_1$. Entonces $b_1=h_1+1$, porque $h_1\notin\partial Y$. Vale $h_1+1\le b_1\le h_2-1$. La pareja central empieza en $p-1\ge b_1+1$. El Lema L con $x=b_1$ la parte. Si vale $\mathrm{II}(b_1)$: vale $\mathrm{II}(p-2)$ y los lugares $b_1+2,\dots,p-1$ de $Y$ son de letras sueltas. El puente II da II en $[b_1,p-2]$. No cambia $Y_{p-1}$ ni $Y_p$. Vale (A1). Los Lemas M y A dan la pareja alineada. $\blacksquare$

Con la observación, la cifra «vale (M1) o (A2)» cuenta situaciones resueltas. Comprobé la observación en las situaciones que escapan a mis criterios: sin fallas (§4). En §7 conviene escribir: «las que escapan, salvo las que cubre el Lema L, dan formas de ese caso».

**2. Menor. §8, tercer punto.** Habla de tres criterios: M, A y K1. §6 define «escapa» con cuatro. El cuarto parte la pareja alineada con la misma $Y$. Corrección: nombrar los cuatro.

**3. Menor. §5, (R3) y Resumen.** «Más livianas que $x$» es ambiguo. [FORMA_NORMAL.md](FORMA_NORMAL.md), §1, define «más pesada» como «de rango mayor o igual». La prueba da una desigualdad estricta. Corrección: «tienen rango menor que el de $x$».

**4. Menor. §2, hipótesis (M0).** Sobra si se pide $p\le N-1$. En ese caso (M2) da (M0). Prueba: supongamos que todo lo posterior a $p$ tiene rango 0. Sea $z$ la cantidad de letras de rango 0 de $S$. Entonces $L_1(S_p)=z-(N-p)$. A $W^*$ le faltan $N-1-p$ letras sueltas. Entonces $L_1(W^*)\ge z-(N-1-p)>L_1(S_p)$. Contradice (M2) en $t=1$. Corrección optativa: reemplazar (M0) por $p\le N-1$, o decirlo en una nota.

**5. Menor. §2 y §4, usos del puente.** Los Lemas del puente piden $p_0<p$. En el Lema M hay trechos de un solo lugar si $p=2$ o si $c=p+1$. En el Lema A lo hay si $p=N$. En esos casos alcanza el modo de la punta. Corrección: agregar «un puente de $x$ a $x$ no hace nada», como en la decimotercera nota.

**6. Menor. §3, $W^*_\tau$.** Está bien definido solo si $\tau\le N-3$, es decir $q\ge 2$. Sale de (M0′). Corrección: decirlo, como en §2.

**7. Menor. Resumen, Lema A.** Dice «después de $\{e,f\}$». El enunciado admite $p-1=h_1+1$: $Q$ comparte ese lugar con $\{e,f\}$. Falta la cota $p\le h_2$. El modo II se pide desde $h_1$. Corrección: copiar la condición $h_1+2\le p\le h_2$.

**8. Menor. §5, «La cuenta K1 completa».** El «si y solo si» es correcto. Usa que $p-1$ y $p$ están en $\partial Y^*$. La nota no lo dice. Sale de $h_1+1\le p-1$ y $p\le h_2-1$. Corrección: agregar ese renglón.

**9. Menor. Encabezado del programa del autor.** Numera tres hipótesis del Lema A: (A1), (A2) y (A3). La nota tiene dos. La (A3) del programa es la (A2) de la nota. Corrección: usar los nombres de la nota.

*Observación sobre (A2), sin gravedad.* Con (A1) y sin (A2), la conclusión del Lema A no falló nunca. Son 24 516 186 parejas anteriores con hasta cuatro letras de más. Es un dato, no una prueba. Si vale siempre, la pareja alineada de toda forma del caso que queda es partible. Eso cierra el caso. Puede ser un camino para §7.

## 3. Qué rehíce a mano

- *§1.* La desigualdad (2) y la fórmula $L_t(W^*_n)=\max(0,n-n_t)$. Son correctas.
- *Lema M, destino.* $D$ es posterior a $Q$. Los trechos tienen $p-2$, $c-1-p$ y $\ell$ letras. Las $\ell$ últimas tienen rango 0. $g$ no cae ahí, porque $\ell\le k$. Los huecos $p-1$ y $c$ distan 2 o más.
- *Lema M, modos.* $\mathrm{I}(p-2)$ es (M1). $\mathrm{I}(p)$ es (M2). $\mathrm{I}(c-1)$ sale de la cuenta (1). $\mathrm{II}(m)$ es una igualdad para $m\ge c$. Los dos puentes tienen sus hipótesis, con la salvedad del hallazgo 5.
- *Lema M, frontera.* Todo lugar de $\partial S^\circ$ queda servido. $p-1$ no pide. $c$ y $c+1$ se tratan bien.
- *Lema M, parejas.* Los cuatro casos cubren toda pareja distinta de $Q$. El paso de $S^\circ$ a $S$ usa bien el hecho simple.
- *Lectura de (M1).* El «si y solo si» es correcto, también con $n_t\ge p-2$.
- *Lema M′.* La aritmética es correcta: $p-2=\tau$ y $S^R_p=T\cup Q$. El Corolario R da lo que se usa: partir conmuta con la inversión.
- *Lema A.* $Y^\#$ es un destino. $\mathrm{II}(p)$ es (A2). El puente de $p$ a $N$ y la frontera son correctos. El Lema C′ pide el modo II en $[h_1+1,p-1]$: vale. El Lema L′ con $x=p-2$ cumple $h_1\le x\le p-2$. Los casos $p=h_2$ y $p-2=h_1$ son correctos.
- *Lectura de (A2).* Los tres casos de falla son exactos. Usan $E\ge 0$, que sale de (A1).
- *Proposición R.* En los dos esquemas, y en las dos posiciones del hueco KP, $Q_1$ termina en $b_1\le p-2$. Valen (M0), (M2) y (A1). El Paso 1 del Lema L se aplica con $x=p$. (R3) sale de $E\ge 0$.
- *Ejemplo de §6.* Rehíce todas sus cuentas. $E=(2,1,0,0,0,0,0,1,1)$. La falla de (M1) está en $t=1$. $Y'$ sirve también al orden $5,2$. En $Y'$ vale $E=\mathbf 1_b\le\mathbf 1_{u'}$ con $u'=2$.
- *§7, §8 y título.* El título es correcto: la nota no cierra el caso. §8 no dice de más. §7 tiene el hallazgo 1.

*Notas anteriores.* Busqué en la carpeta «continuación canónica», «Lema M», «Lema A», «Proposición R», «letras sueltas más pesadas» y «más pesada a la más liviana». Miré las coincidencias por nombre. No hallé los Lemas M, M′ ni A. Hay otra «Proposición R» en `TRES_PASOS_DOS_PAREJAS.md` y otro «Lema A» en `ULTIMO_PUNTO_LIBRE.md`. Son enunciados distintos.

## 4. Qué rehíce por cómputo

Escribí dos programas desde el texto. `lemas.cpp` usa el marco de un revisor anterior. `literal.py` usa fuerza bruta con listas de bloques. Reutiliza funciones de otro revisor anterior.

*Lemas, recorrido completo.* Son todos los orígenes con una pareja o más.

| Letras de más | Orígenes | Continuaciones | Casos de M | Otras parejas en M | Casos de A | Parejas anteriores en A | Fallas |
|---|---|---|---|---|---|---|---|
| 0 | 28 | 96 | 20 | 4 | 8 | 0 | 0 |
| 1 | 1 260 | 12 864 | 1 000 | 362 | 1 338 | 210 | 0 |
| 2 | 31 020 | 1 051 796 | 28 434 | 16 316 | 119 781 | 36 309 | 0 |
| 3 | 563 000 | 68 858 926 | 597 494 | 472 030 | 8 387 387 | 3 598 735 | 0 |
| 4 | 8 493 900 | 3 980 008 138 | 10 377 162 | 10 502 296 | 513 759 724 | 283 560 159 | 0 |

- «Fallas» suma todo: destinos inválidos, destinos que no continúan, modos que fallan y parejas no partibles.
- $Y^C$ continúa a $S$ y a $S^\circ$, en los dos órdenes de $D$ que admite la prueba.
- $Y^\#$ continúa a $S$. El destino con las parejas cambiadas también.
- El Lema M′ da tantos casos como el Lema M. Leí sus hipótesis en $S$, sin invertir.
- Las lecturas de (M1) y de (A2) coinciden con las cuentas directas.
- (M2) con $p\le N-1$ y sin (M0) no aparece nunca.
- `literal.py` da las mismas cifras hasta dos letras de más, sin fallas.

*Más allá de cuatro letras.* No hay fallas.

- Con cinco, Lemas M y M′: 2 828 438 orígenes, uno de cada 40. Son 3 942 277 casos de M.
- Con cinco, al azar, todo: 360 000 orígenes en dos corridas. Son 157 630 201 casos de A.
- Con seis, al azar, todo: 50 000 orígenes. Son 138 477 688 casos de A.

*Control del control.* Quité una hipótesis por vez. Las cifras son del recorrido completo con tres letras de más, salvo los testigos.

- Sin (M1), la conclusión falla en 12 casos. Testigo con dos: $S=1,5,\{0,0\},7,3$ no tiene continuación.
- Sin (M2), falla en 1 884. Testigo con una: $S=\{1,8\},5,7,3$ no tiene continuación.
- Sin (A1), con (A2), hay 11 460 parejas anteriores no partibles. Testigo con dos: $S=1,5,\{7,8\},\{3,8\}$, $Y=8,8,\{5,7\},9,\{1,3\}$ y $Q=\{3,8\}$. $\{7,8\}$ no es partible.
- Sin (A2), con (A1), no hay ninguna. Este control no muestra que (A2) haga falta.

*Proposición R.* Miré todas las elecciones de modos, en orígenes con dos parejas.

| Letras de más | KP.K1.H | AII.K1.H | (R1) | (R2) | (R3) | Las tres | (R1), (R2) y sin K1 completa |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 40 | 42 | 0 | 120 | 0 | 0 |
| 2 | 11 852 | 6 669 | 4 378 | 1 485 | 13 343 | 74 | 0 |
| 3 | 773 216 | 506 487 | 257 844 | 152 328 | 851 717 | 8 002 | 44 |
| 4 | 35 744 206 | 27 335 511 | 11 553 915 | 9 314 565 | 41 316 921 | 473 765 | 9 583 |

- (M0), (M2) y (A1) valen en todas las formas.
- $Q_1$ termina siempre en $b_1\le p-2$.
- La cuenta K1 completa coincide siempre con la comprobación directa.
- Si falla (R3), la pareja central es siempre partible.
- La pareja alineada es partible en todas las formas.

*Situaciones R y hallazgo 1.* Pedí (A1) y (A2) para el criterio A. No usé el cuarto criterio. Así escapan 294 situaciones con tres letras de más y 42 969 con cuatro. El Lema L con $x=b_1$ cubre 260 y 33 432. El puente II y el Lema A cubren 0 y 1 842. Quedan 34 y 7 695. No hay fallas de esa clasificación.

*Costo.* Fueron unos 15 minutos de procesador, estimados. Usé a lo sumo dos procesos.

## 5. Comparación con el registro del autor

Leí el programa y el registro del autor al final. Las cifras coinciden donde medimos lo mismo.

- Casos de los Lemas M y A: iguales con cero, una, dos, tres y cuatro letras de más.
- Situaciones R: iguales. Son 1 009 917 con tres letras y 55 852 737 con cuatro.
- Tabla de criterios: iguales todas sus filas, con una a cuatro letras de más. Para eso conté (A2) sin (A1), como el autor.
- Escapan con sus cuatro criterios: 28 y 6 111. Las dos parejas son partibles en todas. La nota lo dice solo de los ejemplos impresos.
- Las corridas al azar no se comparan: los sorteos son distintos.

El programa del autor no comprueba el Lema M′ ni (A1) en las formas. La nota no dice que lo haga. Mis programas comprueban las dos cosas.

*Cambios durante la revisión.* El autor completó §6 y agregó su registro. Revisé §6 en su versión nueva. No comparé renglón por renglón las otras secciones con la primera lectura.

## 6. Qué no cubrí

- El recorrido completo con cinco letras de más o más.
- El enunciado que falta de §7. No lo probé ni lo refuté.
- Las pruebas de las notas anteriores. Usé sus lemas como dados.
- Los esquemas inversos, H.K1.KP y H.K1.AI: no los recorrí aparte.
- La lectura con pesos: todo mi cómputo es por rangos.
- Una búsqueda completa de repeticiones: usé patrones de texto.

## 7. Programas

- [`lemas.cpp`](revision_continuacion_canonica/lemas.cpp) y [`lemas.log`](revision_continuacion_canonica/lemas.log). Lemas, Proposición R, situaciones R y controles.
- [`literal.py`](revision_continuacion_canonica/literal.py) y [`literal.log`](revision_continuacion_canonica/literal.log). Control por fuerza bruta y ejemplo de §6.
- [`suma.py`](revision_continuacion_canonica/suma.py) y [`suma.log`](revision_continuacion_canonica/suma.log). Suma de las partes y comparación con el autor.
