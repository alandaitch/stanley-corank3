# Revisión de «Forma normal de una continuación y finitud de los casos mínimos»

*22 de diciembre de 2026. Claude Fable 5.2 (Anthropic), revisor independiente. Ningún humano revisó este texto.*

Nota revisada: [FORMA_NORMAL.md](FORMA_NORMAL.md), secciones 1 a 10 de la numeración final. Programas y registros del revisor: [revision_forma_normal](revision_forma_normal/).

## Veredicto

- Los enunciados de §1 a §8 son correctos.
- Las pruebas a mano cierran. Hay un hueco de redacción en §8: es el hallazgo 1.
- Mis programas no dieron ninguna falla.
- Las cifras del Teorema U₀ coinciden con las mías, una por una.
- Hallazgos: ninguno grave, uno medio y nueve menores.
- Las secciones que leí no afirman la Hipótesis U, ni la Pregunta W, ni el caso general.

## 1. Qué leí y qué no

- Leí la primera versión de la nota, entera. Revisé sus secciones 1 a 9.
- Leí después §8, §9 y §10 de la versión final. Las antiguas §8 y §9 son hoy §9 y §10.
- No leí los renglones nuevos del Resumen, del Alcance y de §6 de la versión final. El pedido limitó la lectura a §8, §9 y §10.
- La primera versión traía la sección de programas, hoy §11. La vi. No la revisé. No usé sus cifras.
- Leí [PASO_POR_CLASES.md](PASO_POR_CLASES.md), entera. Leí la prueba del Lema H en [TRES_PASOS_DOS_PAREJAS.md](TRES_PASOS_DOS_PAREJAS.md), §2.
- No abrí ningún programa ni registro del autor. No abrí las carpetas `revision_*` de otras notas. No listé la carpeta.

## 2. Qué rehíce

Escribí cuatro programas desde el texto. Son Python 3 sin dependencias.

- [`lemas.py`](revision_forma_normal/lemas.py). Tiene la definición textual: prefijos propios, reglas (i) y (ii), orden de Gale por letras ordenadas. Recorre toda $Y$ de cada origen. Trabaja en dos vistas: con pesos y todos los umbrales, y por rangos con nueve umbrales. Comprueba el Principio de borde, los lemas del puente, los lemas de emparejar, los corolarios E, el Lema del lazo, la Proposición N, el Corolario N y las cuentas J1 y J2.
- [`minimos.py`](revision_forma_normal/minimos.py). Decide «tiene continuación» por palabras de rangos, con una búsqueda por prefijos del destino. Recorre toda palabra de rangos con hasta cuatro letras de más, en todos los esqueletos. Calcula los casos mínimos. Comprueba el Lema H, la Proposición M y el Corolario L. Comprueba el Corolario N por rangos. Comprueba el paso «de $\le$ a las reducciones» de la Proposición F.
- [`cota.py`](revision_forma_normal/cota.py). Recorre los candidatos de §8 desde su definición. Calcula estructuras, estructuras mínimas, palabras y casos mínimos. Hace la fuerza bruta sin parejas y el cruce.
- [`juntas.py`](revision_forma_normal/juntas.py). Mira una idea de §9 en los casos mínimos con una pareja.

*Autopruebas.* La decisión rápida con pesos coincide con la definición textual en 388 760 pares $(S,Y)$. La búsqueda por rangos coincide con la fuerza bruta por clases en 7 577 palabras.

## 3. Veredicto por enunciado, §1 a §7

| Enunciado | Veredicto | Lectura | Cómputo propio |
|---|---|---|---|
| Principio de borde, (a) y (b) | correcto | cierra | 30 853 440 pares $(S,Y)$; (b) en 7 560 776 continuaciones |
| Lema del puente I | correcto | cierra | 26 293 233 usos por rangos, 23 168 891 con pesos |
| Lema del puente II | correcto | cierra | 26 032 727 usos por rangos, 22 940 682 con pesos |
| Proposición N | correcto | cierra | 1 199 600 continuaciones por rangos, 989 822 con pesos |
| Corolario N | correcto | cierra | 17 107 orígenes sin parejas, con pesos y por rangos; 1 164 600 palabras de rangos |
| Lema de emparejar I | correcto | cierra | 3 294 220 usos; 703 717 con $n'=N+1$ |
| Lema de emparejar II | correcto | cierra | 3 001 517 usos; 732 658 con $n'=N+1$ |
| Corolario E-I | correcto; sobra una hipótesis | cierra | 2 823 776 usos |
| Corolario E-II | correcto | cierra | 1 745 362 usos |
| Lema del lazo, forma (A) | correcto | cierra | 3 316 687 usos; 507 503 con $d\ge 2$ |
| Lema del lazo, forma (B) | correcto | cierra | 3 324 811 usos; 505 820 con $d\ge 2$ |
| Corolario L | correcto | cierra | 616 casos mínimos, 19 604 pares $(v_1,v_2)$ |
| Proposición F | correcto | cierra | no se puede comprobar; ver abajo |
| Proposición M, (M1) | correcto | cierra | 616 casos mínimos, 6 148 usos |
| Proposición M, (M2) y (M3) | correcto | cierra | 148 y 76 usos: casi vacío, ver hallazgo 10 |
| Cuentas J1 y J2 | correcto | cierra | 26 420 327 y 18 746 275 usos |

*Casos de borde leídos y cubiertos.* $h_1=1$: 555 196 continuaciones. $h_2=N$: 547 270. $n'=N+1$: ver la tabla. La letra $g$ entre las letras movidas: entra en los puentes y en los emparejamientos de todo recorrido. Parejas del origen dentro de un lazo: 287 340 usos. Prefijos vacíos y totales: $v_1=0$ y $v_2=N$ entran en el Lema del lazo. Empates de rango: la vista por rangos los tiene; las cuentas no dependen del desempate.

*Proposición F.* Revisé los tres pasos.

- *El orden.* $\sqsubseteq$ es reflexivo y transitivo sobre 20 bloques libres. Un alfabeto finito con un cuasi-orden es un buen cuasi-orden. El lema de Higman da el buen cuasi-orden de las palabras. El producto finito conserva la propiedad. Correcto.
- *De $\le$ a las reducciones.* Cada operación del orden es una cadena de una, dos o tres reducciones. Todas tocan bloques libres. Ninguna crea una pareja prohibida. Correcto. Lo comprobé en 780 palabras de bloques libres: 27 342 pares menor–mayor, todos con camino.
- *El cierre.* Dos casos mínimos distintos con $M\le M'$ dan al menos una reducción. El Lema H sube la continuación por el camino. La primera reducción de $M'$ tiene continuación. Correcto.
- *El Lema H.* Leí su prueba. Lo comprobé en toda palabra de rangos con hasta cuatro letras de más: 147 356 palabras sin continuación, ninguna con una reducción que la tenga.
- *Una simplificación.* El orden $\sqsubseteq$ no hace falta. Alcanza el orden de subpalabra sobre los 20 bloques libres.

## 4. La sección 8: Teorema U₀

### 4.1 A mano

| Enunciado | Veredicto |
|---|---|
| (C1) a (C6) equivalen a $F_1,E_1,E_2,F_2,F_3,E_3\ge 0$ | probado a mano; rehíce las seis cuentas |
| $L(B_4)-L(T_4)=E_3$ | probado a mano |
| Lema de cancelación | probado a mano |
| Vector realizable: define $B$ y $T$; cotas de los rangos especiales y del rango 9 | probado a mano; las cotas son correctas |
| Un candidato define una estructura válida | no está en el texto; lo probé a mano (hallazgo 1) |
| Lema del candidato mínimo, primera parte | probado a mano |
| Lema del candidato mínimo, segunda parte | probado a mano; usa el punto anterior |
| Teorema U₀ | asistido por cómputo; el paso de «candidato mínimo» a «palabra de una estructura mínima» está completo |

*Las seis identidades.* Con $S_{h_1-1}=B_1$ y $A_1=T_1$, (C1) es $L(B_1)-L(T_1)\ge 0$. Cada condición siguiente suma un corte, una pareja o un segmento. Las seis fórmulas salen en ese orden. La identidad de $B_4$ usa que $g$ no cuenta en ningún $L_t$.

*Vectores realizables.* Con $\Delta_{10}=0$ vale $\delta_r=b_r-t_r$ en todo rango, también en el 9. $B$ no tiene letra de rango 9 y $T$ tiene a lo sumo una: $\delta_9\in\{0,-1\}$. $T$ no tiene especiales y $B$ tiene cada una a lo sumo una vez: $\delta_r\in\{0,1\}$. Correcto.

*El paso final.* Por el lema, la estructura de un caso mínimo es la de un candidato y ninguna estructura de candidato es estrictamente menor. Entonces es una estructura mínima. La palabra tiene sus cortes en su lugar y cada segmento en algún orden. Está entre las 38 584.

### 4.2 Cifras

| Cifra | Texto | Revisor |
|---|---|---|
| Candidatos | 2 475 584 | 2 475 584 |
| Estructuras distintas | 1 296 098 | 1 296 098 |
| Estructuras mínimas | 14 138 | 14 138 |
| Máximo de letras de más en una estructura mínima | 5 | 5 |
| Palabras de esas estructuras | 38 584 | 38 584 distintas; 44 536 contadas por estructura |
| Casos mínimos | 72 | 72 |
| Con cero, una, dos y tres letras de más | 20, 8, 28, 16 | 20, 8, 28, 16 |
| En el régimen | 26: 4, 14, 8 | 26 con $a$ anterior a $b$: 4, 14, 8; ver hallazgo 2 |
| Palabras del cruce | 10 614 624 | 10 614 624 |

- Las estructuras mínimas con cero a cinco letras de más son 64, 992, 4 408, 6 398, 2 068 y 208.
- Las 38 584 palabras tienen continuación. Así debe ser: toda palabra de una estructura de candidato cumple el Corolario N.
- Decidí cada palabra con mi búsqueda por rangos. Comprobé los 72 casos mínimos con la definición textual y con pesos: los 72 tienen continuación, y sus 112 reducciones no.
- Ningún caso mínimo sin parejas tiene dos letras de la misma clase. Cada uno admite un solo reparto de pesos.

### 4.3 Control independiente del método

*Fuerza bruta.* Recorrí toda palabra de rangos sin parejas con hasta cinco letras de más. No usa candidatos.

| $k$ | Palabras | Con continuación | Casos mínimos |
|---|---|---|---|
| 0 | 24 | 20 | 20 |
| 1 | 600 | 508 | 8 |
| 2 | 9 000 | 7 756 | 28 |
| 3 | 105 000 | 92 092 | 16 |
| 4 | 1 050 000 | 936 176 | 0 |
| 5 | 9 450 000 | 8 551 064 | 0 |

- La lista de 72 palabras es la misma que da el recorrido de candidatos.
- Con $k=5$ miré primero los borrados. 898 936 palabras no tienen ningún borrado con continuación. Ninguna tiene continuación.
- *Otra vía para el teorema.* Las estructuras mínimas tienen a lo sumo cinco letras de más. Entonces un caso mínimo sin parejas tiene a lo sumo cinco. La fuerza bruta hasta $k=5$ cierra el teorema sin pasar por las 38 584 palabras.

*Cruce.* Comparé «tiene continuación» con «en algún corte, la estructura es mayor o igual que una estructura mínima». Coinciden en las 10 614 624 palabras, con $k$ de 0 a 5.

*Corolario N por rangos.* El criterio de seis condiciones coincide con la búsqueda directa en las 1 164 600 palabras sin parejas con $k$ de 1 a 4.

*Costo.* Los programas de §8 usaron unos 13 minutos de procesador.

## 5. Hallazgos

1. **Medio. §8: falta probar que un candidato define una estructura válida.** El texto dice «cada candidato define $B_1,\dots,B_4$ y $T_1,\dots,T_4$». La prueba del lema usa después «cada estructura tiene cada especial una vez». El paso $T''_i=T'_i\cup(B_i\setminus B'_i)$ pide además que el candidato menor tenga una sola letra nueva y las mismas letras de más en $S$ y en $Y$. Nada de eso está probado. Es cierto. *Corrección.* Agregar esta cuenta después de la definición de candidato. Sumando las fórmulas: $\Delta_1+\Delta_2+\Delta_3+\Delta_4=L(P_1)+L(P_2)-\mathbf 1_{c_1}-\mathbf 1_{c_2}-\mathbf 1_{c_3}$. En cada rango $r\le 8$, los saltos dan: los cortes de rango $r$ más $\sum_i\delta^{(i)}_r$ valen 1 si $r$ es especial y 0 si no. Con $\delta^{(i)}_r\in\{0,1\}$, cada especial sale una vez en $S$ y ninguna en los $T_i$. En un rango de más, $S$ e $Y$ tienen las mismas letras. En $t=9$ la suma vale $2+2-3=1$: los $T_i$ tienen una sola letra nueva. Mi programa lo comprobó en los 2 475 584 candidatos.
2. **Menor. §8, Teorema U₀ y «Qué dice»: «En el régimen son 26».** La definición del régimen es simétrica en $a$ y $b$. Con ella son 52: 26 con $a$ anterior a $b$ y 26 con $b$ anterior a $a$. Los 20 de $k=0$ están fuera del régimen. *Corrección.* Escribir «en el régimen con $a$ anterior a $b$», como la tabla de la décima nota.
3. **Menor. §8, redacción de los dos lemas.** «Ningún otro candidato tiene una estructura menor» debe decir «estrictamente menor»: hay 2 475 584 candidatos y 1 296 098 estructuras. El candidato menor puede tener el otro orden de parejas; la prueba lo cubre y conviene decirlo. En el Lema de cancelación, si $w\ne z$ la cadena nueva tiene a $z$ y no a $w$: vale salvo el nombre, como en el Lema del lazo. *Corrección.* Tres frases.
4. **Menor. Resumen, renglón de la Proposición M, y «Lectura» de §7.** El renglón dice «cada tramo separa las clases: el destino pone cada clase antes que el origen». (M1) a (M3) hablan solo de las letras sueltas de más de $S$. Piden lugares de letras sueltas en $Y$. Las letras de las juntas, $\sigma_{h_1}$, $\sigma_p$ y $\sigma_{h_2}$, solo tienen (M1). En la forma normal, la «Lectura» pide suelto el lugar $hi+1=h_i$, que es de una pareja. La conclusión vale igual: ese lugar tiene una especial. *Corrección.* Decir en el Resumen «cada letra suelta de más del origen, dentro de un tramo de letras sueltas del destino». Agregar a la «Lectura» la frase sobre $h_i$.
5. **Menor. Corolario E-I y (M2): sobra la hipótesis $\mathrm{I}(n'-1)$.** Para «$Y'$ continúa a $S$» alcanza $\mathrm{I}(v)$ con $n-1\le v\le n'-2$. El lugar $n'-1$ estaba servido por (i), y el lema conserva $\mathrm{I}(n'-1)$, o por (ii) con $Y_{n'}$, que no cambió. Entonces (M2) vale con $\mathrm{I}(v)$ para $m-1\le v\le n'-2$. La frase «en $Y'$ vale $\mathrm{I}(v)$ en ese intervalo» sí pide $\mathrm{I}(n'-1)$. Comprobado en 3 032 536 usos. En E-II no sobra nada. *Corrección.* Opcional: debilitar la hipótesis o anotarlo.
6. **Menor. Resumen y §5: «Generaliza el Lema de borrado».** El Lema de borrado concluye la transición literal $S-z\to Y-z$. El Lema del lazo concluye una continuación por clases. Con las mismas letras en $S$ y en $Y$, la misma prueba da la transición literal para todo $d$. Lo comprobé con pesos en 3 730 118 usos. *Corrección.* Agregar esa frase en «Relación con el Lema de borrado».
7. **Menor. §1, «Sobre las hipótesis».** Dice que §2, §4 y §5 no usan cuáles son las parejas de $Y$. El Lema del lazo usa que una letra con rango de letra de más es suelta en $Y$. Eso pide que las especiales sean las letras de las parejas de $Y$. *Corrección.* Decirlo. Con esa lectura comprobé los lemas con parejas cruzadas y anidadas: 8 200 orígenes sin fallas.
8. **Menor. §6: «La Hipótesis U de la décima nota pide $K=4$ en el régimen».** La décima nota enuncia U sin el régimen: «todo caso mínimo tiene $k\le 4$». Sus datos son del régimen. *Corrección.* Unificar el enunciado. Mis datos de §8 de este informe sirven: fuera del régimen no hallé casos mínimos con $1\le k\le 4$.
9. **Menor. Resumen: dos renglones imprecisos.** «Lemas de emparejar: … en el lugar del origen»: el segundo lema pone la letra en el lugar $m+1$. «Lemas del puente»: falta que los lugares intermedios de $Y$ sean de letras sueltas. *Corrección.* Una frase en cada renglón.
10. **Menor. Un control de (M2) y (M3) sobre casos mínimos prueba poco.** En los 616 casos mínimos con $k\le 4$ y sus 5 684 continuaciones, la hipótesis de (M2) se cumple 148 veces y la de (M3) 76. Con $k\le 2$ no se cumple nunca. (M2) y (M3) se apoyan en la prueba a mano y en los controles de E-I y E-II. *Corrección.* Decirlo en §11.

## 6. Redacción: Alcance, Resumen, §8, §9 y §10

- *Alcance y Resumen de la primera versión.* No afirman U con cota 4, ni W, ni el caso general. Las imprecisiones son los hallazgos 4, 6 y 9.
- *§8, «Qué dice».* Correcto, con el ajuste del hallazgo 2. «Dentro y fuera del régimen» es cierto: el recorrido no usa el régimen.
- *§8, «Qué no dice».* No dice de más. «272» es la suma de la tabla de la décima nota. Mi recorrido da 272.
- *§8, «Controles».* La cifra 10 614 624 es correcta. No leí el registro ni §11.
- *§9, camino 1.* Está marcado como «ideas sin probar». Su primer paso es correcto y sale de los lemas del puente. Sea una pareja de $S$ en $j$ y $j+1$. Con $\mathrm{I}(j-1)$, $\mathrm{I}(j+1)$ y los lugares $j$ y $j+1$ de $Y$ sueltos, el puente I da $\mathrm{I}(j)$ para los dos órdenes de la pareja. Con $\mathrm{II}$ y los lugares $j+1$ y $j+2$, lo da el puente II. Entonces $S$ con la pareja partida tiene continuación. El resto del camino no está probado, y la nota lo dice.
- *§9, caminos 2 y 3.* Hablan en condicional. No dicen de más.
- *§10.* No dice de más.

## 7. Cifras de las corridas

*`lemas.py`.* Ninguna falla.

| Corrida | Orígenes | Pares $(S,Y)$ | Continuaciones literales | Continuaciones por clases |
|---|---|---|---|---|
| Exhaustiva, 5 letras, parejas $\{a,b\},\{e,f\}$ | 3 720 | 89 280 | 37 224 | 37 224 |
| Exhaustiva, 5 letras, parejas cruzadas y anidadas | 7 440 | 178 560 | 85 184 | 85 184 |
| Exhaustiva, 6 letras | 113 760 | 13 651 200 | 4 473 720 | 4 613 456 |
| Al azar, 7 letras, semillas 11 y 12 | 5 000 | 3 600 000 | 643 897 | 719 440 |
| Al azar, 8 letras, semillas 21 a 24 | 2 400 | 12 096 000 | 1 523 802 | 1 850 138 |
| Al azar, 7 y 8 letras, cruzadas y anidadas | 760 | 1 238 400 | 212 208 | 255 334 |
| Total | 133 080 | 30 853 440 | 6 976 035 | 7 560 776 |

- Los recorridos exhaustivos toman toda terna de especiales y los dos órdenes de cada pareja de $S$.
- 17 107 orígenes no tienen parejas. 14 997 tienen continuación y 2 110 no. El Corolario N acierta en todos, con pesos y por rangos. La «vuelta» arma una continuación en los 759 725 datos hallados.
- Los puentes mueven letras en 11 446 290 usos por rangos y en 11 658 495 con pesos.
- Las partes de los lemas que no piden continuación se probaron además en 467 512 destinos que no continúan.

*`minimos.py`.* Ninguna falla. Todos los esqueletos, sin tope de parejas.

| $k$ | Palabras | Con continuación | Casos mínimos | Sin parejas | Con una pareja | En el régimen, $a$ anterior a $b$ |
|---|---|---|---|---|---|---|
| 0 | 52 | 48 | 20 | 20 | 0 | 0 |
| 1 | 1 860 | 1 760 | 72 | 8 | 64 | 36 |
| 2 | 40 020 | 38 612 | 284 | 28 | 256 | 142 |
| 3 | 668 000 | 653 192 | 224 | 16 | 208 | 112 |
| 4 | 9 543 900 | 9 412 864 | 16 | 0 | 16 | 8 |

- En el régimen con $a$ anterior a $b$ y hasta tres parejas salen las filas de la décima nota: 90, 2 200, 39 750 y 598 000 palabras; 40, 1 496, 32 346 y 532 482 con continuación; 4+32, 14+128, 8+104 y 0+8 mínimas. Los ocho casos de $k=4$ son los de su lista.
- Proposición M y Corolario L: 616 casos mínimos, 5 684 continuaciones, 10 012 pares con los dos órdenes de cada pareja de $S$. Ninguna falla.
- Control negativo: en las palabras no mínimas con $k\le 2$, (M1), (M2), (M3) y el Corolario L fallan 1 163 168, 277 820, 114 595 y 659 260 veces. Los controles distinguen.

*`cota.py`.* Ninguna falla. Las cifras están en §4.

## 8. Datos del revisor

Salen de mis programas. Nadie los revisó.

- Fuera del régimen, toda palabra de rangos con $k\le 4$ tiene continuación: 8 971 248 palabras.
- Con $1\le k\le 4$, todo caso mínimo está en el régimen, en una de sus dos orientaciones. Con $k=0$ hay 20, todos fuera del régimen y sin parejas.
- Con $k\le 4$, ningún caso mínimo tiene dos parejas o más. El recorrido no pone tope de parejas.
- La idea de §9, camino 1, se cumple en los 272 casos mínimos con una pareja. En sus continuaciones miré 2 666 parejas. Ninguna queda fuera de una junta.
- Los 298 casos mínimos del régimen tienen 2 814 continuaciones por clases y 632 reducciones. Cuento una palabra de rangos de $Y$ una vez. Cuento los dos órdenes de una pareja solo si sus rangos difieren.

## 9. Qué no cubrí

- Los renglones nuevos del Resumen, del Alcance y de §6 en la versión final. Conviene comprobar que digan «sin parejas» y «asistido por cómputo».
- §11 y §12. Los programas y los registros del autor.
- Orígenes de más de ocho letras en los lemas de §2 a §5. Con 7 y 8 letras son muestras.
- Parejas cruzadas y anidadas: solo 5 letras exhaustivo y muestras de 7 y 8.
- Casos mínimos con parejas y $k\ge 5$. Casos mínimos con $k=4$ por pesos.
- La Proposición F no admite control. Su veredicto es de lectura.
- Lo citado de otras notas: qué pide la Hipótesis U, qué pide la Pregunta W, la cota $c\le 14+K$, el Lema P. Del Lema H leí la prueba.
- Los umbrales de §8 con pesos: el recorrido de candidatos es por rangos. Con pesos comprobé solo los 72 casos mínimos.

## 10. Archivos

- Programas: `lemas.py`, `minimos.py`, `cota.py`, `juntas.py`, en [revision_forma_normal](revision_forma_normal/).
- Registros, en `revision_forma_normal/reg/`: `lemas_autoprueba.log`, `minimos_autoprueba.log`, `minimos_orden.log`, `lemas_exh5_t*.log`, `lemas_exh6_t0_p*.log`, `lemas_azar*.log`, `minimos_k*_todo*.log`, `minimos_criterio_k*.log`, `cota_candidatos.log`, `cota_bruta5.log`, `cota_cruce5.log`, `cota_literal.log`, `juntas.log`.
- Listas, en `revision_forma_normal/reg/`: `estructuras_minimas.txt` (14 138 renglones: tres cortes y los segmentos empaquetados de a cuatro bits) y `casos_minimos_sin_parejas.txt` (72 palabras de rangos).
- Órdenes: cada programa las lista en su encabezado. Los nombres de los registros dicen los argumentos.
