# Revisión de UNIDADES.md

9 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [UNIDADES.md](UNIDADES.md) en su versión de 176 líneas. Los números de línea remiten a esa versión. Llamo probado a lo que tiene prueba a mano. Llamo comprobado a lo que sale de un cómputo finito.

## 1. Qué leí

- [UNIDADES.md](UNIDADES.md), entera.
- [FRANJA.md](FRANJA.md), §1 y §2.
- [BANDAS.md](BANDAS.md), §1 a §3, y el Teorema S″ de la §5.
- [TEOREMA_R_SAT_BANDAS.md](TEOREMA_R_SAT_BANDAS.md): Resultados, §1 y el Corolario.
- [TEOREMA_IMPAR.md](TEOREMA_IMPAR.md): Resultados y §4.
- El [informe de D′](../../continuacion-2026-11-27/informe.md), §1 a §4.
- El Corolario m par de [TEOREMA_PAR.md](TEOREMA_PAR.md).
- [RESULTADO.md](RESULTADO.md), §1 a §5.

Escribí mi verificador desde esos textos. Implementé D′, el reparto del desperdicio, los pisos, $\Gamma$, el Lema F₄ y la serie. Usé dos programas del repositorio como caja negra, solo para cruces. Son [dprima.py](../../revision/continuacion/teoremaA/dprima.py) y [lib_bandas.py](revision_bandas/lib_bandas.py). Leí [segmentos/unidades.py](segmentos/unidades.py) y sus registros al terminar mi verificador (§7).

## 2. Dictamen

No hallé errores ni huecos de prueba. Revisé a mano los seis enunciados de las §2 a §7. Revisé también el Corolario y su cadena de citas. Todo es correcto. El Corolario cierra el caso abierto de TEOREMA_IMPAR, §4.

Mi verificador no halló fallas. Recorrió todos los espacios rotulados con $n \le 8$. Recorrió además 43.816 espacios de nueve familias. Construyó y comprobó el ideal del teorema en 1.054.365 pares $(Q, u)$. La búsqueda adversaria no bajó de 1 el margen del Lema 4 (b). Tampoco bajó de 1 el margen de la conclusión del Teorema 6. Reproduje las cuatro corridas de la §9.

Hallé un error de hecho en la §10 (E1). La nota afirma un hallazgo de cómputo falso: $\ell_1 \ge u$. E1 no toca ninguna prueba. Los otros hallazgos son menores (M1 a M5) u observaciones (O1 a O10).

| afirmación | dictamen | base |
|---|---|---|
| Lema 1 (§2) | correcto; ver O4 | probado; relajación del modelo por punto con $n$ impar $\le 41$ |
| Lema 2, F₄ (§3) | correcto; ver M4 | probado; 64.754 ideales del modo `f4` |
| Teorema 3, caso 1 (§4) | correcto; ver O1 | probado; $K'(e) \ge B(e)$ en todo punto con $\lambda_2(e) \ge u$ |
| Lema 4 (a) | correcto | probado; comprobado con $W$ calculado como desperdicio |
| Lema 4 (b) | correcto; ver O2 | probado; margen mínimo 1 |
| Lema 4 (c) | correcto | probado; margen mínimo 0 |
| Lema 4 (d) | correcto; ver O3 | probado; el orden es admisible (informe, §4) |
| Lema 5 (§6) | correcto | probado; 19.190.605 casos enteros; z3: `unsat` |
| Teorema 6, caso 2 (§7) | correcto | probado; margen mínimo 1 |
| Teorema de las unidades | correcto | probado; 1.054.365 pares $(Q, u)$ |
| Corolario (§8) | correcto; ver M1, M2 y O6 | probado, más las pruebas asistidas que hereda |
| Cifras de la §9 | reproducidas | las cuatro salidas coinciden línea a línea |
| §10: "$\ell_1 \ge u$ en todos los espacios probados" | falso | E1 |
| Estilo | 19 frases de más de 15 palabras | O9 |

## 3. Las pruebas

### Lema 1

Probado. Revisé los dos casos de la elección de $k$ en FRANJA, §2, caso A.

- Con $k = \lceil Y/2 \rceil$, (Y1) da $2k \le Y + 1 \le V_3 - 2\delta$. Con $\sum_q t_q = V_3$ sale la cota de $u$.
- Con $k = k_0 = -\delta$, vale $u = 1 - 2\delta = \mu - 1 - \sum_q d_q$.
- Vale $d_q - t_q \ge \varphi(d_q)$, pues $3t_q \le 2d_q + 1$.
- Vale $e \le 1 + 3\varphi(e)$ para todo $e \ge 0$.
- La última desigualdad pide $\mu - 1 \ge u$. Sale de la cota de $u$, pues $\varphi \ge 0$.

Comprobado con `lema1.py`. El programa usa solo los datos por punto de la prueba. Calcula por programación dinámica el mayor $V$ de cada $(n, \mu, \delta, V_3)$. Recorrí todo $n$ impar hasta 41. Hubo 96.670 casos con $k \ge 1$. Todos cumplen $2C \ge n(2k + 1)$, más fuerte que el lema (O4). El margen mínimo es 1.

### Lema 2 (F₄)

Probado.

- $e$ no es lazo ni colazo de $N$: $M$ es simple y $Q - e$ tiene rango tres.
- La pieza $A$ tiene la serie de $(M/e)^*$. Lo confirma el conteo directo en 25.741 ideales de F₄.
- La inclusión de $\{x + y \le n - 4,\ y \le n - 2 - B(e)\}$ vale. Revisé los casos $B(e) = 0$ y $B(e) \ge 1$. Una frase intermedia es imprecisa (M4).
- La rotación de $\Gamma(Q - e)$ da $G' \subseteq \{y \le n - 2 - K'(e)\}$.
- El cierre por $z$ usa $K'(e) \ge B(e)$. Sin esa hipótesis, $G$ no es ideal en 20.844 de 24.544 puntos.
- La pureza vale: un maximal de $G$ es maximal en su pieza.

### Teorema 3

Probado. Sea $t$ la cantidad de rectas de tres puntos por $e$. Vale $n - 1 = \lambda_2(e) + 2t + B(e)$. Así $B(e) \le K - 1$. Con $K \ge 3$ vale $K'(e) \ge K - 1$. Con $K = 2$ vale $B(e) = 0$. Comprobé $K'(e) \ge B(e)$ en todo punto con $\lambda_2(e) \ge u$, no solo en uno. La rama del casi lápiz no ocurre (O1).

### Lema 4

- (a) Probado: es la identidad (3) del informe, con demanda nula. Comprobado con $W$ calculado como desperdicio.
- (b) Probado. Revisé el reparto paso a paso.
  - Cargo regular. Si $f_i > u_i$, faltan al menos $f_i - u_i$ largos entre $f_p$ y $f_i$. Una ronda regular no retira esos largos: antes retiraría las filas más largas. Así son reservas. Con filas de largo $\kappa$ repetidas, faltan aún más largos.
  - Salida doble del nivel 1. Si la primera fila es más corta, la segunda le carga una unidad. Ese cargo cuenta como salida posterior.
  - Final de la corrida. No hay desperdicio nuevo: D′ no retira las filas de $\Lambda$.
  - La cota $z \le J + 1$. Cada nivel sale a lo sumo una vez. Solo el nivel 1 reserva dos filas.
  - Primer caso. En $R$ ya salieron los niveles $p' + 1, \dots, J$. Todos son $\ge 2$, pues el nivel 1 sigue activo.
  - La redacción tiene cuatro detalles (O2).
- (c) Probado.
- (d) Probado. El informe, §4, deja libres el orden inicial y la unidad suelta que se quita. El orden de la nota es uno de ellos. Mi verificador pone una unidad suelta al frente y el resto al azar.

Comprobé (a) a (d) en cada corrida de D′. Con un orden inicial al azar, (d) falla en 77.347 espacios. Así la elección del orden hace falta.

### Lema 5

Probado. Revisé las dos identidades y las cotas de cada caso. Comprobé 19.190.605 casos enteros con $n \le 150$. El menor valor de $2\max(A, B) - 2T$ es 7, en $(n, K, J, u) = (6, 3, 1, 2)$. Mi codificación z3 da `unsat` sobre los reales. Si quito una de las cuatro hipótesis, da `sat`.

### Teorema 6

Probado.

- La primera cota de $b$ cuenta las rectas de dos puntos, más $L_0$ y $L_1$.
- La segunda cota usa $(L_0 - L_1) \times (L_1 - L_0)$. Pares distintos dan rectas distintas.
- El Lema 5 aplica: $1 \le J \le K - 2$ y $u \le \kappa - 1$.
- Las filas de $\Lambda$ con largo $< u \le \kappa - 1$ tienen largos distintos. Su área es a lo sumo $\binom{u}{2}$.

Comprobé cada paso en cada par $(Q, u)$ del caso 2. Los márgenes mínimos fueron $b - T = 5$ y $\operatorname{área}(\Lambda) - \binom{u}{2} = 6$.

### Corolario

Probado, salvo M1 y M2. La cadena cierra.

- TEOREMA_IMPAR, §4, deja abierta solo la franja con $m$ impar, $H \le p - \delta$ y $k \ge 1$.
- FRANJA, §2, da allí R-sat con $k \le p - 1$ bandas. Con $n = 2p + 1$ vale $u = 2k + 1 \le n - 2$.
- El Corolario de TEOREMA_R_SAT_BANDAS pide que $G_Q^0$ contenga $U$.
- BANDAS, §5, Teorema S″, acepta todo ideal puro con la serie de $Q$ (O6).
- El Lema 1 y el Teorema de las unidades dan ese ideal.
- Falta decir por qué $Q$ tiene rango tres (M2).

### Lo que no revisé

- El Teorema A del informe: $\Gamma$ es puro con la serie de $Q$. Lo tomé del informe. Mi verificador comprueba cada $\Gamma$ que arma.
- La cota $k \le p - 1$ de FRANJA, §2. La revisó REVISION_FRANJA.
- Las pruebas asistidas de TEOREMA_IMPAR y TEOREMA_PAR. Tienen sus revisiones.

## 4. Hallazgos

### E1. "$\ell_1 \ge u$" en la §10

Gravedad: error de hecho. No toca ninguna prueba.

La línea 162 afirma que el cómputo halló $\ell_1 \ge u$ en todos los espacios probados. Agrega un margen $\ge 4$ en el caso 2. Las dos afirmaciones son falsas. Además, `unidades.py` no calcula $\ell_1$. Ningún registro las respalda.

- Contraejemplo. Sea $n = 17$, con $L_0 = \{0, \dots, 7\}$ y $L_1 = \{7, \dots, 14\}$. Las otras rectas grandes son $\{0, 8, 15, 16\}$, $\{1, 9, 15\}$ y $\{2, 10, 16\}$. Vale $K = 8$, $\kappa = 9$, $J = 6$ y $\sum_q \lambda_2(q) = 136 = 17 \cdot 8$. Con $u = 8$ es el caso 2. D′ da $\ell_1 = 7 < u$. El Teorema 6 vale allí: $\Gamma'$ contiene las ocho unidades.
- El margen 4 falla aun con $n = 6$. Sean $L_0 = \{0, 1, 2\}$ y $L_1 = \{2, 3, 4\}$. Con $u = 2$ es el caso 2, y $\ell_1 = 3$.
- Mis búsquedas hallaron $\ell_1 - u = -2$ en un espacio con $n = 45$.

El registro `revision_unidades/ejemplo.log` muestra los dos ejemplos. Arreglo: reemplazar la frase por estas.

> La desigualdad $\ell_1 \ge u$ falla en el caso 2. Un ejemplo tiene $n = 17$, $L_0 = \{0, \dots, 7\}$ y $L_1 = \{7, \dots, 14\}$. Sus otras rectas grandes son $\{0, 8, 15, 16\}$, $\{1, 9, 15\}$ y $\{2, 10, 16\}$. Allí $u = 8$ y $\ell_1 = 7$.

### M1. "Prueba a mano" (línea 13)

"Ningún paso usa z3 ni un cómputo" vale para las §2 a §7. El Corolario hereda pruebas asistidas por z3. TEOREMA_IMPAR, línea 13, las enumera: TEOREMA_PAR, la franja alta y TEOREMA_IMPAR. Arreglo:

> - **Prueba a mano.** Las §2 a §7 no usan z3 ni cómputos. Sobre los reales, z3 confirma la desigualdad del Lema 5. El Corolario hereda las pruebas asistidas de TEOREMA_PAR, de la franja alta y de TEOREMA_IMPAR.

### M2. El rango de $Q$ en el Corolario (línea 143)

El teorema pide $Q$ de rango tres. La prueba del Corolario no lo justifica. Arreglo: agregar estas frases después de "Ponemos $u = 2k + 1$."

> Con $C \ge 1$, una recta tiene exactamente dos puntos de $Q$. Con $n \ge 5$, $Q$ no es colineal. Así $Q$ tiene rango tres.

### M3. El resumen del Lema 1 (línea 10)

El resumen omite $H \le p - \delta$. Tampoco dice que $k$ es el de FRANJA, §2. Arreglo:

> - **Lema de la cota.** Sea la franja con $H \le p - \delta$ y $k \ge 1$ bandas de FRANJA, §2. Entonces $u = 2k + 1$ cumple $\sum_q \lambda_2(q) \ge nu$ (§2).

### M4. Los cortes de $A$ (líneas 63 y 73)

La línea 63 dice: "Los cortes contienen todo entero de $[1, \lambda_2(e)]$". Falla si $\lambda_2(e) = n - 1$. Allí la composición tiene $n - 1$ unos, y $n - 1$ no es un corte. La prueba no cambia: el caso $B(e) = 0$ lo cubre. Arreglo:

> Los cortes contienen todo entero de $[1, \min(\lambda_2(e), n - 2)]$.

La línea 73 tiene el mismo detalle. Arreglo:

> El Lema 2 da las unidades con $i < \min(\lambda_2(e), n - 2)$. Vale $u \le \min(\lambda_2(e), n - 2)$.

### M5. Lo que controla `unidades.py` (líneas 14 y 158)

La línea 158 dice que el programa controla el Lema 4 (a). No lo controla. La función `controla_dprima` define $W = b - \operatorname{área}(\Lambda)$ (línea 347 del programa). Allí (a) es una definición. El programa controla la suma de (a) y (b). Mi verificador calcula $W$ como desperdicio y comprueba (a) aparte, sin fallas. Arreglo de la línea 158:

> En cada espacio controla $b - \operatorname{área}(\Lambda) \le \lfloor \kappa/2 \rfloor + \binom{J+1}{2}$. Esa cota reúne el Lema 4 (a) y (b). Controla también el Lema 4 (c) y la conclusión del Teorema 6.

Arreglo de la segunda frase de la línea 14:

> Controla también las cotas del caso 2 en las corridas de D′ (§9).

Otra opción: calcular $W$ como desperdicio en el programa.

### Observaciones

- **O1. Rama vacía del Teorema 3.** Línea 73. Aquí $Q - e$ nunca es colineal. Si lo fuera, $Q$ sería un casi lápiz. Allí vale $\sum_q \lambda_2(q) = 2n - 2 < nu$. Arreglo: reemplazar las dos frases de esa rama por estas.

  > $Q - e$ no es colineal. Si lo fuera, $Q$ sería un casi lápiz. Allí vale $\sum_q \lambda_2(q) = 2n - 2 < nu$.

  Quitar además "Si no," de la frase siguiente.

- **O2. Redacción del Lema 4 (b).**
  - Línea 90: "carga una unidad a cada una". Puede haber más de $f_i - u_i$ reservas. Arreglo: "carga una unidad a $f_i - u_i$ de ellas".
  - Línea 95: "cada cargo retira una de las $p'$ filas". Un cargo no retira filas. Arreglo: "cada cargo viene de una de las $p'$ filas".
  - Línea 95: "una ronda posterior". Arreglo: "una ronda posterior a la creación de $r_\ell$".
  - Línea 98: la suma recorre $\ell \le z$. Arreglo: "Sumando sobre $\ell \le z \le J + 1$".
- **O3. El orden de los pisos supone $\ell_1 \ge 1$.** Línea 30. Arreglo: escribir "Si hay unidades sueltas, una va primero". En el caso 2, el Lema 4 (c) da $\ell_1 \ge 1$. En el Lema 2 sirve cualquier orden (informe, Teorema A).
- **O4. El Lema 1 da $2C \ge nu$.** Línea 45. La prueba usa $\lambda_2(q)$ solo por $c_q \le \lambda_2(q)$. Con $d_q$ en lugar de $e_q$ sale $2C \ge nu$. Es más fuerte, pues $\sum_q \lambda_2(q) \ge \sum_q c_q = 2C$. Arreglo opcional:

  > Así $\sum_q d_q \le n + 3(\mu - 1 - u)$. Con $c_q = \mu - d_q$ queda $2C \ge (n - 3)(\mu - 1) + 3u \ge nu$. Como $c_q \le \lambda_2(q)$, vale el lema.

- **O5. Dos usos de $W$.** La línea 28 llama $W$ al desperdicio. Las líneas 26 y 59 usan $W$ para el total de una composición. Arreglo: usar $S$ en las líneas 26 y 59.
- **O6. Cita del Teorema S″.** Línea 143: "Aquí $G_Q^0$ es cualquier ideal puro con la serie de $Q$". Lo da el Teorema S″ de BANDAS, §5. RESULTADO.md, línea 17, nombra en cambio los ideales de D′. Arreglo: agregar "(BANDAS, §5, Teorema S″)".
- **O7. La cara entera.** Línea 164. BANDAS, línea 67, expresa una creencia sin prueba sobre $\Gamma$. La nota no la refuta: usa $\Gamma'$. Además, $\Gamma'$ tiene a lo sumo $\kappa$ unidades. Así $\Gamma'$ contiene $F$ solo si $K = 2$. Arreglo:

  > BANDAS, §3, conjetura sin prueba que en $\Gamma$ solo el piso 1 contiene $F$. Esta nota no la decide. $\Gamma'$ tiene a lo sumo $\kappa$ unidades. Así contiene $F$ solo si $K = 2$.

- **O8. La fila `aritmetica` de la §9.** El modo recorre los enteros con $\lceil nu/2 \rceil$ y $\lfloor \kappa/2 \rfloor$. Es la forma que usa el Teorema 6. Es más débil que el Lema 5. z3 sí controla el Lema 5. Mi recorrido controla el Lema 5 en los enteros: el mínimo de $2\max(A, B) - 2T$ es 7. Arreglo: escribir "la cota del Teorema 6 en los enteros con $n \le 150$".
- **O9. Estilo.** Diecinueve frases pasan de 15 palabras. Cuento cada fórmula como una palabra. La tabla da un arreglo para cada una.
- **O10. Marcador.** La línea 15 dice "Revisión. Pendiente."

| línea | arreglo de O9 |
|---|---|
| 9 | "Entonces hay un ideal puro con la serie de $Q$ y las unidades $(n - 3 - i, i, 0)$. Aquí $0 \le i < u$ (§7)." |
| 12 | "Lo prueba una cuenta de área sobre las filas libres al final de D′. Ver §5 a §7." |
| 22 | "Si existe, $L_1$ es la mayor recta distinta de $L_0$ con tres puntos o más. Tiene $J + 2$ puntos." |
| 24 | "Un **ideal puro con la serie de $Q$** es un ideal de orden $G \subset \mathbb{N}^3$. Tiene dos propiedades." |
| 55 | "Como en el Lema F de BANDAS, $e$ no es lazo ni colazo de $N$. Entonces" y sigue la fórmula. |
| 59 | "Ordenamos esos tamaños así. Primero van $\lambda_2(e)$ unos. Después va un dos por cada recta de tres puntos. Al final van los tamaños $\ge 3$." |
| 71 | "Entonces hay un ideal puro con la serie de $Q$ y las unidades $(n - 3 - i, i, 0)$. Aquí $0 \le i < u$." |
| 84 | "(d) Sea $u \le \kappa$. Supongamos que $\Lambda$ tiene una fila de largo $\ge u$. Entonces los pisos $1, \dots, u$ empiezan con una unidad suelta." |
| 93 | "Así, los cargos a una reserva vienen de filas distintas. Cada una es más larga que la reserva y se retira después." |
| 95 | "Sea una ronda posterior con $p'$ niveles activos. Supongamos que empieza con a lo sumo $p'$ filas libres más largas que $r_\ell$." Se borra "Aquí $p'$ cuenta sus niveles activos." |
| 100 | "Así los ladrillos del piso $s$ suman las filas ocupadas por etiquetas $\ge s$." |
| 100 | "Entonces $\ell_s$ cuenta las filas de largo $\ge s$ sin etiqueta $\ge s$. Entre ellas están las filas libres al final." |
| 122 | "El modo `aritmetica` de segmentos/unidades.py recorre los enteros. También pide a z3 la negación sobre los reales." |
| 126 | "Entonces $\Gamma'$ es puro con la serie de $Q$. Contiene las unidades $(n - 3 - i, i, 0)$, para $0 \le i < u$." |
| 145 | "Con $n$ par, los Teoremas P y P+ daban Stanley con $C \ge 1$ y $V_3 \ge 1$. Ver SEGMENTOS.md, §8, y TEOREMA_P_MAS.md." |
| 149 | "Cada ideal pasa tres controles. Es un ideal de orden. Es puro de grado $n - 3$. Tiene la serie de $Q$." |
| 158 | "El modo `familias` toma espacios de cinco familias. Cuatro son: al azar, rondas de bloques, dos rectas grandes y grillas. La quinta toma subconjuntos de $\mathrm{PG}(2, q)$, con $q \in \{2, 3, 5, 7\}$." |
| 158 | La segunda frase larga se arregla con M5. |
| 162 | Se arregla con E1. |

## 5. Verificador propio

Está en [revision_unidades/](revision_unidades/). Hace estos controles.

- Valida cada espacio: cada par de puntos está en una sola recta.
- Calcula la serie con la fórmula de BANDAS, §1. La compara con un conteo directo de los conjuntos generadores de $Q$. Lo hace con $n \le 12$ en las familias y con $n \le 16$ en el modo `serie`.
- Corre su propio D′ con el reparto del desperdicio del informe, Lema 2. $W$ es el largo retirado menos el pago ponderado.
- Comprueba el Lema 4 (a) a (d) en cada corrida. En (b) comprueba también la cota de cada reserva, $z \le J + 1$ y $\sum (u_0 - u_1) \le \lfloor \kappa/2 \rfloor$.
- Arma los pisos con una unidad suelta al frente y el resto al azar. Quita siempre la última unidad suelta.
- Construye el ideal del teorema para cada $u$ de 2 a $\min(\lfloor \sum_q \lambda_2(q)/n \rfloor, n - 2)$. Usa F₄ en el caso 1 y $\Gamma'$ en el caso 2.
- Comprueba cuatro cosas en cada ideal. Es un ideal de orden. Es puro de grado $n - 3$. Tiene la serie de $Q$. Contiene las unidades $(n - 3 - i, i, 0)$ con $i < u$.
- En el caso 1 comprueba $K'(e) \ge B(e)$ en todo punto con $\lambda_2(e) \ge u$. En el caso 2 comprueba cada paso del Teorema 6.

Uso nueve familias de espacios:

- al azar;
- con muchas rectas de dos puntos;
- con dos rectas grandes;
- grillas;
- puntos enteros del plano real;
- subconjuntos de $\mathrm{PG}(2, q)$, con $q \in \{2, 3, 4, 5, 7, 8, 9, 11\}$;
- lápices;
- casi lápices;
- peines: una recta grande cortada por rectas de tres puntos.

| corrida | espacios | pares $(Q, u)$ | ideales comprobados | fallas |
|---|---|---|---|---|
| `exhaustivo 4 8` | 441.815: todos los rotulados con $n \le 8$ | 675.351 | 156.696 de F₄; 441.815 $\Gamma'$; 441.434 $\Gamma$ con orden al azar | 0 |
| `familias 20000 1` | 19.905 | 153.649 | 15.505 de F₄; 19.905 $\Gamma'$; 18.100 al azar | 0 |
| `familias 20000 2` | 19.911 | 153.794 | 15.650 de F₄; 19.911 $\Gamma'$; 18.137 al azar | 0 |
| `familias 4000 3 24 48` | 4.000, con $24 \le n \le 48$ | 71.571 | 5.310 de F₄; 4.000 $\Gamma'$; 3.820 al azar | 0 |
| `f4 5000 3 6 30` | 4.978 | — | 64.754 de F₄, con 769.119 unidades | 0 |
| `serie 3000 4 16` | 2.772, con $n \le 16$ | — | 2.772 $\Gamma'$ y 25.741 de F₄, contra el conteo directo | 0 |
| `prueba` | — | — | D′ igual a `dprima_simple` en 2.697 corridas; serie igual a `lib_bandas` en 356 espacios | 0 |

En total comprobé 1.253.550 ideales. La fórmula de la serie coincidió con el conteo directo en 461.425 espacios.

## 6. Búsqueda adversaria

Busqué violar el Lema 4 (b), el Lema 4 (c) y el Teorema 6. Usé cuatro recorridos.

- Todos los espacios rotulados con $n \le 8$.
- Todos los perfiles de D′ con $n \le 24$: 2.073.686 perfiles. Un perfil es $(n, K)$ con los tamaños de las rectas grandes secundarias. D′ y los pisos dependen solo del perfil. Mi conjunto de perfiles contiene a los realizables.
- Búsqueda local sobre perfiles: 150.000 pasos por margen, con $8 \le n \le 60$.
- Búsqueda local sobre espacios: 60.000 pasos por margen, con $8 \le n \le 32$.

Cada búsqueda local minimiza un margen. Un margen negativo refutaría una afirmación.

| margen | qué mide | mínimo hallado |
|---|---|---|
| $m_b = \lfloor \kappa/2 \rfloor + \binom{J+1}{2} - W$ | Lema 4 (b) | 1 |
| $m_r$: cota de cada reserva menos sus cargos | prueba de (b) | 0 |
| $m_c = \min_s (\ell_s - \#\{f \in \Lambda : f \ge s\})$ | Lema 4 (c) | 0 |
| $m_6 = \min(\max \Lambda, t^*) - u$, con $t^*$ los pisos iniciales con unidad al frente | Teorema 6 | 1 |
| $b - T$ | Teorema 6 con el Lema 5 | 5 |
| $\operatorname{área}(\Lambda) - \binom{u}{2}$ | Teorema 6 | 6 |
| $\ell_1 - u$ | §10; no es un teorema | $-2$ en espacios; $-3$ en perfiles |

La cota (b) nunca se alcanzó. La cota (c) y la cota de cada reserva sí se alcanzan.

| control negativo | resultado |
|---|---|
| pisos con orden inicial al azar | (d) falla en 77.347 espacios |
| pisos con los ladrillos primero | el piso 1 no empieza con unidad en 500 espacios |
| F₄ sin $K'(e) \ge B(e)$ | $G$ no es ideal en 20.844 de 24.544 puntos |
| caso 2 con $u = t^* + 1 \le \kappa - 1$ | faltan unidades en 305 espacios; todos cumplen $\sum_q \lambda_2(q) < nu$ |
| Lema 5 sin una hipótesis | z3 da `sat` en las cuatro |

## 7. Comparación con `segmentos/unidades.py`

Leí el programa y sus registros después de terminar mi verificador.

- El método coincide. D′ toma la menor fila suficiente en cada salida. Los pisos ponen una unidad suelta al frente y quitan la última. El programa pone después los ladrillos, en el orden de las cadenas. El mío los mezcla al azar con las otras unidades.
- Reproduje las cuatro corridas de la §9. Las salidas coinciden línea a línea con `segmentos/unidades_*.log`.
- El margen mínimo del Lema 4 (b) es 1 en los dos verificadores.
- Los dos recorren 19.190.605 casos del Lema 5. Su margen 4 es de la forma entera (O8). Mi margen de la forma real es 7/2. Los dos están en $(n, K, J, u) = (6, 3, 1, 2)$.
- El programa no comprueba (a) por separado (M5).
- El programa construye F₄ solo en el punto de mayor $\lambda_2$.
- El programa no compara la serie con un conteo directo.
- El programa no calcula $\ell_1$ (E1).

## 8. Reproducción

Desde `revision_unidades/`, con Python 3 y z3:

```
python3 verificador.py prueba
python3 verificador.py serie 3000 4 16
python3 verificador.py f4 5000 3 6 30
python3 verificador.py familias 20000 1
python3 verificador.py familias 20000 2
python3 verificador.py familias 4000 3 24 48
python3 verificador.py exhaustivo 4 8
python3 verificador.py negativos 5000 5 6 30
python3 lema1.py 41
python3 lema5.py enteros 150
python3 lema5.py z3
python3 perfiles.py exhaustivo 5 24
python3 perfiles.py local 150000 21 8 60 m_b
python3 perfiles.py local 150000 22 8 60 m_c
python3 perfiles.py local 150000 23 8 60 m_r
python3 perfiles.py local 150000 24 8 60 m_6
python3 perfiles.py local 150000 25 8 60 l1
python3 adversario.py 60000 11 8 32 m_b
python3 adversario.py 60000 12 8 32 m_c
python3 adversario.py 60000 13 8 32 m_r
python3 adversario.py 60000 14 8 32 m_6
python3 adversario.py 60000 15 8 32 l1
python3 adversario.py ejemplo
python3 estilo.py ../UNIDADES.md
```

La corrida `exhaustivo 4 8` tarda 4 minutos. La de `perfiles.py exhaustivo 5 24` tarda 9. La de `lema1.py 41` tarda 5. Las demás tardan a lo sumo 3 minutos.

Corrí desde `segmentos/` los cuatro comandos de la §11 de la nota. Así reproduje la §9. La salida está en `reproduce_unidades.log`.

## 9. Archivos

Todos están en [revision_unidades/](revision_unidades/).

| archivo | contenido |
|---|---|
| `nucleo.py` | espacios, serie, D′, reparto, pisos, $\Gamma$, F₄ y controles de ideal |
| `espacios.py` | las nueve familias de espacios |
| `verificador.py` | modos `prueba`, `familias`, `f4`, `serie`, `exhaustivo` y `negativos` |
| `lema1.py` | Lema 1: relajación del modelo por punto |
| `lema5.py` | Lema 5: enteros y codificación z3 propia |
| `perfiles.py` | perfiles de D′: recorrido completo y búsqueda local |
| `adversario.py` | búsqueda local sobre espacios y los ejemplos de E1 |
| `estilo.py` | largo de las frases |
| `prueba.log`, `serie.log`, `f4.log` | registros de los modos homónimos |
| `familias_s1.log`, `familias_s2.log`, `familias_grandes.log` | registros del modo `familias` |
| `exhaustivo_n8.log`, `negativos.log` | espacios rotulados y controles negativos |
| `lema1.log`, `lema5_enteros.log`, `lema5_z3.log` | aritmética de los Lemas 1 y 5 |
| `perfiles_exhaustivo.log`, `perfiles_local_*.log`, `adv_*.log` | búsqueda adversaria |
| `ejemplo.log` | los dos ejemplos de E1 |
| `reproduce_unidades.log` | salida de las cuatro corridas de la §9 |
