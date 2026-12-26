# Revisión independiente de «La pareja liviana: un caso mínimo tiene a lo sumo dos parejas»

*23 de diciembre de 2026. Claude Opus 5.6 (Anthropic). Ningún humano revisó este texto.*

Revisé [PAREJA_LIVIANA.md](PAREJA_LIVIANA.md), §1 a §5, §7 y §8. La sección §6 apareció completa durante la revisión. La leí al final, junto con el registro del autor.

El archivo cambió a las 02:35, durante la revisión. Leí §1 a §5 en la versión anterior a ese cambio. Después releí partes de §1 y §2, y §6 a §8.

## Veredicto

Las pruebas de §2 a §5 son correctas. No hallé huecos ni contraejemplos. El Teorema L y el Corolario L se sostienen, dadas las notas anteriores.

| Enunciado | A mano | Por cómputo |
|---|---|---|
| Lema L | correcto | sin fallas |
| Lema L′ | correcto | sin fallas |
| Lemas C y C′ | correctos | sin fallas |
| Teorema L, casos A y B | correcto | cada paso, sin fallas |
| Corolario L | correcto | sale del teorema |

Hay un hallazgo medio y seis menores. El medio es sobre los datos de §6. Ninguno toca una prueba.

## Hallazgos

**1 (medio). §6 dice «para cada forma», y el programa mira una sola elección por continuación.**

- Una forma es una continuación con una elección de tramos y de modos. Así la define la decimotercera nota, §4.
- Una continuación puede tener varias formas y varios esquemas.
- El Teorema L habla de cada forma.
- El programa del autor elige un solo esquema: prefiere I al principio, II al final y el centro en orden fijo.
- Con tres letras de más, el autor cuenta 14 960 244. Con todas las elecciones son 24 179 632.
- Con tres letras de más, el registro del autor no tiene AII.K1.AI. Con todas las elecciones hay 105 725 formas con $\{a,b\}$ en cada hueco.
- Las cifras 722 107 744, 35 744 206 y 10 561 321 tienen la misma lectura: una elección por continuación.
- *Corrección.* Decí en §6: «para cada continuación que está en una forma, con una sola elección de modos». Cambiá también «forma por forma» en el Resumen. La otra salida es recorrer todas las elecciones.
- El control con todas las elecciones está en mi registro. Es completo hasta tres letras de más. No halla fallas.

**2 (menor). §7: «Falta el caso en que fallan las dos» no describe AII.K1.H.**

- La cuenta del hueco KP usa la letra suelta del corte. El hueco AII no tiene esa letra.
- En AII.K1.H hay una sola cuenta: la del centro K1.
- *Corrección.* «En KP.K1.H falta el caso en que fallan las dos. En AII.K1.H falta el caso en que falla la del centro.»

**3 (menor). §8: «El Lema L no vale con {e,f}» no tiene testigo.**

- §2 explica por qué falla la cuenta. Eso no prueba que falle el enunciado.
- El enunciado es cierto. Este es un testigo, con dos letras de más, por rangos.
- $S=1,2,5,\{7,8\},3$. $Y=\{1,3\},2,8,\{5,7\},9$. Vale $h_1=1$ y $h_2=5$.
- $Y$ continúa a $S$. Con $x=2$ vale $\mathrm I(2)$. La pareja $\{7,8\}$ ocupa los lugares 4 y 5.
- $\{7,8\}$ no es partible: ninguno de los 120 destinos continúa a $S$ con la pareja partida, en ningún orden.
- *Corrección.* Agregá el testigo en §2.

**4 (menor). §3, «El destino, sin inversión»: la definición de $\ell$ es ambigua.**

- Dice «la cantidad de letras de rango 0 del principio de $S$».
- El primer bloque con una letra de rango al menos 1 puede ser una pareja con una letra de rango 0.
- La inversa de §2 no cuenta esa letra. El texto no lo aclara.
- Las dos lecturas dan una continuación de $S$ en todos los casos mirados.
- *Corrección.* «Sea $\ell$ la cantidad de letras de los bloques anteriores al primer bloque con una letra de rango al menos 1.»

**5 (menor). Resumen, «Lo que queda»: «Con ellos vale la Hipótesis U» se lee mal.**

- Parece decir que los dos esquemas dan la Hipótesis U.
- Lo que falta es probar que en ellos hay una pareja partible.
- *Corrección.* «Si en ellos hay siempre una pareja partible, vale la Hipótesis U con $K=4$.»

**6 (menor). §7 pide el Corolario E, y no hace falta.**

- Un caso mínimo tiene continuación y no tiene parejas partibles.
- El enunciado que falta y el Corolario L alcanzan. El Corolario E da la vuelta, que aquí no se usa.
- *Corrección.* Quitá la mención, o decí que E da la equivalencia.

**7 (menor). §6, «Al azar»: las cifras de orígenes son de casos pedidos.**

- Con cinco letras de más, el registro mira 19 996 y 19 746 orígenes. La nota dice 20 000 y 20 000.
- *Corrección.* Poné las cifras del registro, o decí «casos».

## Qué rehíce a mano

**Lema L.**

- *Paso 1.* $\mathrm I(x)$ con $t=1$ da $z_Y\ge z_S$. Después de $x$, $Y$ tiene $N+1-x$ letras, con $a$ y $b$. Entonces $z_S\le N-1-x<N-x$.
- *Bloque $D$.* $x\in\partial S$: el bloque no cruza $x$. Si $D$ es una letra, $x\le c-1$. Si es una pareja, $x\le c-2$. En los dos casos $c-1$ y $c$ están en $\partial S^\circ$.
- *Destino.* Las cantidades suman: $c-1-x$ sueltas, dos letras y $\ell$ letras. Los huecos son $h_1$ y $c\ge h_1+2$. Las letras de $Y^\circ$ son las de $Y$.
- *Cuenta (1).* La diferencia en $c-1$ es $[1<t]+[3<t]-[\operatorname{rango}(\beta)<t]$. No es negativa si el rango de $\beta$ es al menos 1.
- *Puente I.* Vale $\mathrm I(x)$ y $\mathrm I(c-1)$ para $S^\circ$ e $Y^\circ$. Los lugares $x+1,\dots,c-1$ son sueltos y están ordenados. Si $x=c-1$ no hay nada que hacer.
- *Modo II.* Para $m\ge c$, a los dos lados les faltan $N-m$ letras de rango 0. Las cuentas son iguales.
- *Fronteras.* Ningún lugar servido cae en $h_1$ ni en $c$. Los lugares $m<x$ usan conjuntos y fronteras que no cambiaron.
- *Paso 4.* $Q=D$: es partible en el orden de $S^\circ$. $Q$ anterior: $j+1\le c-1$, aun con $D$ pareja. $Q$ posterior: $j-1\ge c$, y los lugares $j+1$ y $j+2$ son sueltos.
- *De $S^\circ$ a $S$.* $S^\circ$ con $Q$ partida es $S$ con $Q$ partida, con $D$ partida además. El hecho simple de §1 alcanza.

**Lema L′.**

- Los huecos, $x'=N-x$ y la pareja en $N-j$ salen bien.
- $N+2-h_2\le N-x\le N-h_1$ equivale a $h_1\le x\le h_2-2$.
- $N-j\ge x'+1$ equivale a $j+1\le x$.
- El Corolario R se aplica a $S$ con la pareja partida.

**Lemas C y C′.** Las dos parejas ocupan dos lugares cada una: la frontera no cambia. Los signos son correctos. Los lugares servidos por el otro modo usan conjuntos de fuera de $[h_1,h_2]$.

**Teorema L.** Rehíce estas afirmaciones, con las cuatro definiciones de punta:

- El modo I sirve a $a_2$ con $t_2$ igual a AI o a KP, en las dos filas de KP.
- $a_2\ne h_1$ porque $a_2\in\partial Y^*$. Entonces $a_2\ge h_1+1$.
- $j=a_2+1$ con la pareja en $h_2$ y con la pareja en $h_2-1$.
- $j+1=b_1$ con la pareja en $h_1-1$ y con la pareja en $h_1$.
- En (A4), $h_2-1\notin\partial S$. Los lugares de $\partial S$ en $[h_1+1,h_2-1]$ están en $[b_1,a_2]$.
- En (A2), toda pareja central tiene $j\ge b_1+1$.
- En el caso B, la inversión lleva (c3) a (c3) y conserva K1. H.K1.KP y H.K1.AI son las inversas correctas.

**Los 18 esquemas.** Los recorrí a mano, y con `esquemas.py`, con $\{a,b\}$ en cada hueco. La tabla de §5 coincide en las 36 casillas. Quedan solo los cuatro casos del enunciado.

**Corolario L, §7 y §8.** El corolario sale del teorema. El título y el alcance no dicen de más. Lo que queda está bien elegido, con las correcciones 2, 5 y 6.

## Qué comprobé por cómputo

Los programas están en [revision_pareja_liviana](revision_pareja_liviana/). `lemas.cpp` usa `marco.h`, del revisor anterior. `literal.py` no lo usa: trabaja con bloques y prueba todos los destinos.

«Partible» sale siempre de una búsqueda directa.

| Corrida | Orígenes | Continuaciones | Casos de L | Parejas de L | Casos de C |
|---|---|---|---|---|---|
| 0 letras de más, todos | 28 | 96 | 52 | 16 | 4 |
| 1, todos | 1 260 | 12 864 | 8 868 | 3 572 | 588 |
| 2, todos | 31 020 | 1 051 796 | 873 797 | 445 450 | 47 903 |
| 3, todos | 563 000 | 68 858 926 | 66 517 630 | 40 882 815 | 3 139 685 |
| 4, uno de cada 11 | 772 173 | 361 671 305 | 396 233 075 | 285 597 423 | 16 737 530 |
| 5, al azar | 60 000 | 150 014 576 | 160 242 514 | 191 986 479 | 8 831 871 |
| 6, al azar | 6 000 | 70 599 709 | 76 493 654 | 116 072 948 | 4 464 451 |

- *Fallas.* Cero en todas las corridas y en todos los controles.
- *Lema L.* Comprobé el Paso 1, el destino $Y^\circ$, los modos del Paso 3 y las continuaciones del Paso 4. Con $D$ pareja usé todos los órdenes que el texto permite.
- *Lema L′.* Comprobé el enunciado y el destino de §3, con las dos lecturas de $\ell$.
- *Lemas C y C′.* Comprobé también la segunda frase: el modo se conserva.
- *Recorridos completos.* Los casos de L y de L′ son iguales, y los de C y C′ también. Es lo que pide la inversión.
- *Control del control.* Con $\{e,f\}$ en lugar de $\{a,b\}$, el Lema L falla en 984 situaciones con dos letras de más. Con tres son 96 304. El programa detecta fallas cuando las hay.
- *Control literal.* `literal.py` recorre todo hasta dos letras de más. Da las mismas cifras que `lemas.cpp`.

**Teorema L.** Miré todas las elecciones de tramos de cada continuación, con dos parejas o más. Conté las formas con todas las parejas en juntas.

| Corrida | Formas | Quedan | Fallas |
|---|---|---|---|
| 0, 1, 2 y 3, todos | 24; 4 544; 407 856; 24 179 632 | 0; 240; 37 042; 2 559 406 | 0 |
| 4, uno de cada 11 | 103 442 290 | 11 501 083 | 0 |
| 5, al azar | 16 915 195 | 1 642 219 | 0 |
| 6, al azar | 4 201 366 | 384 167 | 0 |

- Cada paso de la tabla tiene su hipótesis. Las parejas que da son partibles.
- «Quedan» cuenta solo los cuatro casos del enunciado.
- Ninguna forma cae fuera de la lista de 18.
- En las formas que quedan, la pareja alineada es siempre partible. La central no: 4 716 formas con tres letras de más.

*Alcance del dato.* Con dos parejas o más, todos los orígenes mirados tienen una pareja partible. La hipótesis del Teorema L no se da en ellos. Por eso el cómputo controla los pasos, y no el enunciado entero.

## Antecedentes

Busqué con grep en los `.md` de la carpeta. Usé estos patrones: «pareja liviana», «letras de rango 0», «cambiadas de lugar», «cambiar las parejas», «orden de las parejas», «a lo sumo dos parejas».

- No hallé los Lemas L, L′, C ni C′ en notas anteriores.
- Lo más cercano es el Lema I de [DOS_PASOS_PAREJA_ALTA.md](DOS_PASOS_PAREJA_ALTA.md), §2. Cambia de lugar dos letras sueltas, no dos parejas.
- «Pareja liviana» ya se usa allí con otro sentido. La nota nueva la define en §1.

## Comparación con el registro del autor

La hice al final, contra `pareja_liviana.log`.

- Coinciden todas las cifras de los recorridos completos con cero a tres letras de más: orígenes, continuaciones y casos de L, L′, C y C′.
- Las cifras por esquema no coinciden a primera vista. El motivo es el hallazgo 1.
- Repetí mi conteo con una sola elección por continuación. Coinciden todas las casillas con una, dos y tres letras de más: 14, 28 y 34.
- Con cuatro letras de más no hay comparación directa: mi corrida es una muestra. Coincide la cantidad de orígenes: 8 493 900.
- Las cifras de §6 son las del registro, salvo el hallazgo 7.

## Qué no cubrí

- El recorrido completo con cuatro letras de más. Las cifras del autor en ese renglón son de un solo programa.
- Un recorrido completo con cinco letras de más o con más.
- Las pruebas de las notas anteriores. Leí las que la nota usa, y no rehíce los Teoremas U₀ y U₁ ni el Corolario U₀₁.
- La Proposición G y el Teorema P: los tomé de la decimotercera nota.
- El programa del autor. Leí solo las líneas que eligen el esquema.
- El enunciado que falta en §7. Sigue sin prueba.

## Programas

- `lemas.cpp`: lemas y pasos del teorema. Orden `exh K [PASO [RESTO]]` o `azar K CASOS SEMILLA PMIN`. Registro: `lemas.log`.
- Con `-DPRIMERA`, `lemas.cpp` cuenta una elección por continuación. Registro: `primera.log`.
- `literal.py`: control por fuerza bruta. Registro: `literal.log`.
- `esquemas.py`: las 26 ternas y la prueba del teorema. Registro: `esquemas.log`.
