# Revisión independiente de PARES_SATURADOS_POR_DOBLES

14 de diciembre de 2026. Otra instancia de Claude (modelo Opus), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen: favorable con correcciones.** La prueba del teorema es correcta. No encontré errores que la invaliden. Las correcciones afectan la documentación, un enunciado del test finito, dos justificaciones del §2 y el §8.

## Lo que verifiqué

- **Proposición 1.** Revisé la inducción a mano. $E_k$ es un ideal porque $P_k$ no decrece en $z$. Los divisores de un punto trasladado caen en la losa porque $E_{k-1}\subseteq E_k$. Un punto de la losa con $(z,y)\in E_{k-1}$ queda debajo de $(w_k,z,y)$, pues $(0,z,y)\in G_{k-1}$ y $w_{k-1}\ge1$. Un maximal de la losa tiene $x=w_k-1$ y $(z,y)$ maximal en $E_k$. Los maximales de $E_k$ son las esquinas $(P-1,D_k-P-1)$ con $P<D_k$. Los maximales son exactamente los trasladados y esas esquinas fuera de $E_{k-1}$. Las escaleras vacías del comienzo ($k\le2$, o $k=3$ con $p_1,p_2,p_3$ alineados) no causan problemas: la inclusión es trivial y la traslación de $\varnothing$ es $\varnothing$.
- **Lema 1.** Revisé las dos direcciones. La primera prueba $P_k(z)\le P_{k-1}(z)+w$ para todo $z<D_{k-1}$, incluidas las columnas vacías. En la recíproca, $q>s\ge0$ excluye el corte $0$ y $q<s+c-w\le D_{k-1}$ excluye el corte final. La columna de $z=q-1$ no es vacía.
- **Lema 2.** Revisé los cuatro casos. La cota "toda letra pesa a lo sumo $w$" se usa en tres lugares: la zona vacía de una letra suelta, $c_v\le w$ con inserción posterior y $c_u\le w$ con inserción anterior. Los casos con la letra nueva no la usan.
- **Lema 3.** La zona de una pareja liviana es $(s,s+1)$ o vacía. La de una pareja con anfitrión cae en el interior de un bloque viejo. El lema no exige conservar el orden. El caso particular "comienzo en $[u,u+w]$" es correcto.
- **Prueba por fuerza bruta de los lemas.** Generé 20 000 pares de palabras al azar con pesos de 1 a 6 y fusiones al azar. Comparé la inclusión por definición con el criterio del Lema 1. Probé el Lema 2 con inserción al azar y el Lema 3 con 17 658 palabras que cumplen la hipótesis. No hubo fallas.
- **Serie.** Rehice a mano la serie de la escalera, el intercambio de dos letras sueltas y la resta por fusión. La pérdida es el rectángulo $[s,s+c)\times[D_k-s-c-c',\,D_k-s-c)$. Su serie es $t^{D_k-c-c'}[c][c']$. Con la losa y la traslación queda $t^{n-\alpha-c-c'}[\alpha][c][c']$. Las fusiones de una misma palabra restan regiones disjuntas.
- **Identidad de las ternas.** Calculé $T_N(1,x)$ por enumeración de subconjuntos en 25 matroides al azar de 4 a 6 puntos con pesos de 1 a 3. Comprobé $h_N=H_U-\sum_{\text{ternas}}t^{n-a-b-c}[a][b][c]$. Comprobé también que la pila real, en un orden de inserción al azar, da $h_N$ con la fórmula de $G_k$.
- **Construcción de §3 y §4.** Escribí una simulación abstracta. Recibe clases con tamaños pares, pesos no decrecientes y conjuntos $\mathrm{Sat}$ que cumplen la hipótesis 2. Arma todas las palabras de los pasos 1 a 5, con órdenes maestros, reservas y activaciones al azar. Verifica $E_{k-1}\subseteq E_k$ por definición en cada transición. Verifica que cada corrida sea contigua y que $\mathfrak B$ quede en el extremo correcto. Corrí 6 800 instancias con $r$ de 2 a 7, pesos de 1 a 13 y más de 150 000 transiciones. No hubo fallas. Las instancias incluyen $r=2$, $\mathrm{Sat}(B)=\varnothing$ intermedio, lado derecho con crecimiento, cambio de lado con $A\in\mathrm{New}$ y el paso desde la primera clase. Un control de sensibilidad con palabras al azar detectó fallas en 300 de 300 casos.
- **Proposición 1 sobre la construcción.** En 150 instancias pequeñas construí $G$ completo. Verifiqué el cierre por divisores y el grado $n-3$ de todos los maximales.
- **Desplazamientos.** Con lado derecho, en el separador y en el punto final, el punto anterior es de $A$. La parte libre gana exactamente $\alpha$. Cada pareja de $\mathfrak B(A)$ tiene como anfitrión a sí misma con comienzo $u+\alpha$. Con lado izquierdo el comienzo no cambia. En el primer punto de una clase la transición es por el Lema 2. Ahí todas las letras pesan a lo sumo el peso del punto final de la clase anterior.
- **Cuentas del §5.** Los $a$ puntos de $A$ fusionan $\mathfrak B(A)$: primer punto, tramo inicial, separadores, pisos y punto final. Eso da $am_i/2$ fusiones $Aii$. La saturación da $m_i$ par y excluye las ternas $AAi$, $Aih$ con $h\ne i$ y $CAi$ con $C>A$. La pareja de cada $(a,x)$ ya está en una recta con tercer punto en $i$.
- **§6.** Para $i\notin\mathrm{Sat}(A)$ el par $(A,i)$ no está saturado. La hipótesis 1 da $U_i+2P_i\le(1-\delta)am_i$. El par $(A,A)$ nunca está saturado. Da $3F+\sum_iP_i\le(1-\delta)\binom a2$. Los $Z_{ih}$ con $h\in\mathrm{Sat}(A)$ son nulos. Todas las letras de las clases no saturadas están en la parte libre. Con $L=a-\iota-K-1$ y $s_j\ge\iota+1$ se mantienen $L/a\to1$ y $2T/a^2\to1-1/K$. El redondeo se absorbe como en RESERVAS_POR_TRAMOS, §5.
- **Hipótesis 2.** Revisé los cuatro casos del §1. Los cuatro la cumplen. Las dos ramas de la regla de lado no se superponen: ambas a la vez fuerzan $\mathrm{Sat}(B)=\varnothing$.

Los scripts quedaron en un directorio temporal fuera del repositorio.

## Objeciones

1. **§7 y §1, archivos citados inexistentes.** El §7 cita `control_pares_saturados.py` y `control_pares_saturados.log`. Ninguno de los dos está en el repositorio. El §1 dice "El §7 describe un control por programa". Gravedad: media. La prueba es a mano y no depende del programa. La afirmación de que hubo control no es verificable. Corrección: agregar los dos archivos o borrar el §7 y la frase del §1.

2. **§6, "No se pide margen ni tamaño mínimo".** El test usa una partición del §4 con $\iota\ge1$, $p_j\ge1$ y punto final. Con $K\ge1$ exige $a\ge4$. Con $K=0$ resultan $L=T=0$ y las reservas no están definidas. Con $a=1$ el primer punto sería también el punto final. Su palabra sale del Lema 2 y no puede reordenar la parte libre para preparar las corridas. Gravedad: baja. El teorema asintótico no se afecta. Corrección: escribir "salvo la existencia de la partición del §4, que exige $a\ge4$", como en RESERVAS_POR_TRAMOS, §3.

3. **§2, "Luego $H_U$ solo depende de los pesos".** El intercambio de letras sueltas prueba solo la independencia del orden dentro de cada palabra. No prueba la independencia del orden de inserción. Eso sale de la identificación con el matroide sin ternas. Además el Teorema 1 de RESULTADO está enunciado para pilas anidadas. Gravedad: baja. Corrección: decir que la pila sin fusiones, en orden de pesos no decreciente, es anidada por el Lema 3. Alternativa: decir que la parte de función generatriz del Teorema 1 no usa el anidamiento.

4. **§2, cita de la identidad de la corrección.** APLICACION, §1 deduce la corrección en el marco de pilas virtuales con una recta $L$ y exteriores en posición general. La nota necesita $h_N=H_U-\sum_{\text{ternas}}t^{n-a-b-c}[a][b][c]$ para $N$ arbitrario con rectas de tres puntos. Esa identidad sale directamente del Teorema 1 aplicado a la pila real de $N$. Cada terna se fusiona una sola vez, en la palabra de su último punto, y el rectángulo del §2 da la resta. Gravedad: baja. La identidad es correcta; la verifiqué por enumeración. Corrección: reemplazar la cita por ese argumento de dos líneas.

5. **§8, primera viñeta, "La masa a cada lado de un bloque no disminuye mientras el bloque siga fusionado".** La frase es falsa en general. Vale solo si cada bloque se aloja a sí mismo. Contraejemplo: pesos $a=5$, $x=y=4$ y letra nueva $n=5$. Tomemos $W_{k-1}=[a][xy]$ y $W_k=[xy][a][n]$, con $xy$ fusionada en las dos. El comienzo de $xy$ baja de $5$ a $0$. La zona es $(0,3)$ y no contiene cortes viejos, que son $0,5,13$. Entonces $E_{k-1}\subseteq E_k$; lo comprobé por definición. El anfitrión es la letra $a$. Gravedad: baja. El §8 no forma parte de la prueba, pero la frase sostiene el diagnóstico del límite. Corrección: agregar "si cada bloque es su propio anfitrión" o borrar la frase. Consecuencia: la "ventana de ancho $w$" es una condición del diseño, no una necesidad.

6. **§8, "La hipótesis 2 es un límite del método".** La hipótesis 2 no es el borde exacto del método. Los mismos lemas cubren $\mathrm{Sat}(A)\subseteq\mathrm{Sat}(A-1)$ cuando los bloques que persisten son los más externos de $\mathfrak B(A-1)$. Los bloques disueltos quedan entonces pegados a la parte libre y no encerrados. Ejemplo: $\mathrm{Sat}(2)=\{1\}$, $\mathrm{Sat}(3)=\{1,2\}$, $\mathrm{Sat}(4)=\{1\}$. La hipótesis 2 falla en $A=4$. Con lado izquierdo, $\mathfrak B(3)=[1][2]$ y $\mathfrak B(4)=[1]$. El bloque de $2$ se disuelve junto a la parte libre. La simulación verificó 1 200 instancias de este tipo y de dos variantes, sin fallas. Gravedad: baja. El teorema sigue siendo correcto. Corrección: agregar el caso o suavizar la frase del §8.

7. **§1, hipótesis 1 para el par $(1,1)$.** La primera clase se trata con su pila real. No usa margen interno. La hipótesis 1 exige igual el margen $\delta$ en el par $(1,1)$. Gravedad: muy baja. El teorema es correcto, pero la hipótesis es más fuerte de lo necesario. RESERVAS_POR_TRAMOS tiene la misma redundancia. Corrección: excluir el par $(1,1)$ o dejarlo como está con una nota.

8. **§6, "La hipótesis 1 da, para $i\notin\mathrm{Sat}(A)$, $2F+\sum_iP_i\le\dots$".** La primera desigualdad no depende de $i$. Sale del margen del par $(A,A)$. Su suma recorre todas las clases menores que $A$, y $P_i=0$ si $i\in\mathrm{Sat}(A)$. Gravedad: muy baja, de redacción. Corrección: separar las dos desigualdades y decir de qué par sale cada una.

9. **Lema 2, prueba.** La prueba no dice dónde usa la cota de los pesos. La usa en la zona de una letra suelta, en $c_v\le w$ (inserción posterior) y en $c_u\le w$ (inserción anterior). Gravedad: muy baja. Corrección: agregar esas tres menciones.

## Dudas no resueltas

- No construí matroides reales con pares saturados. La simulación verifica el anidamiento y las cuentas por tipo. No verifica que existan configuraciones con cada patrón de $\mathrm{Sat}$. La saturación impone $\sum_{A:\,i\in\mathrm{Sat}(A)}a\le m_i-1$, porque cada recta por un punto de $i$ con otro punto de $i$ tiene un solo tercer punto. Esa restricción no afecta la prueba.

## Alcance

La nota no prueba la conjetura de Stanley en corrango 3 con pesos. No trata pares saturados por ternas $AAi$, mezclas de $Aii$, $AAi$ y $Aih$, ni pares casi saturados sin margen $\delta$. Tampoco trata patrones de $\mathrm{Sat}$ fuera de la hipótesis 2, ni clases pequeñas en el test finito. Exige $r$ fijo, margen $\delta$ en todos los pares no saturados y clases suficientemente grandes.

## Segunda ronda

**Dictamen de la segunda ronda: favorable con correcciones menores.** La versión corregida prueba el teorema con la hipótesis 2 nueva. No encontré patrones admitidos por la hipótesis 2 en que la construcción falle o sea ambigua. Quedan dos objeciones de redacción en el §8 y un enlace roto.

14 de diciembre de 2026. Otra instancia de Claude (modelo Opus), a pedido de Alan Daitch. Ningún humano revisó este texto.

### Estado de las nueve objeciones

1. **Archivos del §7.** Resuelta. El programa y el registro existen. No los audité en detalle, por pedido.
2. **Tamaño mínimo del test.** Resuelta. El §6 exige $a\ge4$ con $K\ge1$, o $a\ge2$ con $K=0$ y sin demandas.
3. **Definición de $H_U$.** Resuelta. $H_U$ es la serie de la pila real de $N_0$ con pesos no decrecientes. Es anidada por el Lema 3.
4. **Cita de APLICACION.** Resuelta. La identidad se prueba ahora con conjuntos generadores.
5. **Masa a cada lado de un bloque.** Resuelta en parte. La primera viñeta del §8 quedó restringida al bloque que es su propio anfitrión. La tercera viñeta repite la afirmación como necesidad. Ver la objeción nueva 1.
6. **Hipótesis 2 no exacta.** Resuelta. El caso (c) agrega las salidas parciales. El §8 ya no llama "límite" a la hipótesis.
7. **Par $(1,1)$.** Resuelta. La hipótesis 1 pide $j\ge2$.
8. **Desigualdades del §6.** Resuelta. Están separadas y cada una nombra su par.
9. **Prueba del Lema 2.** Resuelta. Nombra los tres usos de la cota de pesos.

### Verificación de los cambios

- **Hipótesis 2 y orden de bloques.** Un bloque nuevo entra siempre entre los bloques que persisten y la parte libre. Entonces el orden físico desde el extremo es el ingreso creciente. Los bloques de igual ingreso entran juntos y se ordenan por salida. En el caso (c), un bloque que queda tiene salida mayor que $A$. Uno que sale tiene salida $A$. Con $e_B(i)<e_B(i')$ el que queda es más externo por ingreso. Con igualdad lo es por la salida. Los que persisten forman un segmento exterior y no cambian de orden. El caso (a) solo agrega bloques internos. El caso (b) disuelve todo y cambia de lado. La propiedad se conserva en cualquier sucesión de operaciones. Un patrón con salidas y entradas a la vez queda excluido: las letras disueltas separarían los bloques nuevos de los que persisten.
- **Regla de lado.** Las ramas son coherentes. Si valen (a) y (c), los conjuntos son iguales y las dos conservan el lado. Si valen (a) y (b), o (b) y (c), un conjunto es vacío y rige el lado izquierdo.
- **Inserción de la última letra.** El Lema 2 admite cualquier lugar. Insertar en un extremo de la corrida de $A$ deja $a$ letras contiguas, con $a$ par. Fuera de ese caso, el extremo opuesto al lado de $C$ es el borde libre o queda fuera del bloque que se disuelve. En el caso (c) no hay corridas, porque $A\notin\mathrm{Sat}(A)$. El caso $A=2$ es el caso particular en que la corrida es toda la palabra.
- **Simulación.** Amplié mi simulación de la primera ronda. Genera patrones al azar con los casos (a), (b) y (c), de 2 a 7 clases, con tamaños de 2 a 10 y pesos de 1 a 10. Arma todas las palabras con la regla nueva, incluido $K=0$. En cada primer punto comprueba que $\mathfrak B$ esté en el extremo, en el orden (ingreso, salida) y con las parejas viejas contiguas. Verifica $E_{k-1}\subseteq E_k$ por definición en cada transición. Corrí 12 000 instancias con unas 320 000 transiciones: unos 12 000 pasos (a), 3 000 pasos (b) y 2 000 pasos (c) con salidas propias. No hubo fallas. También probé una cadena larga válida con $\mathrm{Sat}$ de 2 a 9: $\{1\},\{1,2\},\{1,2,3\},\{1,2\},\{1\},\{1,6\},\{1,6,7\},\{1\}$. Pasó 200 de 200. Dos patrones que violan (c) fallaron en 200 de 200 casos cada uno: el bloque no quedó en el extremo.
- **Serie.** El Lema 1 de RESULTADO da una serie simétrica en las masas de los bloques. Con empates de pesos, todo orden no decreciente da la misma sucesión de pesos. Por eso la construcción sin fusiones tiene serie $H_U$. El argumento de conjuntos generadores es correcto. Al alinear una terna dejan de generar solo los subconjuntos con soporte exacto en la terna. Un soporte con un cuarto punto sigue generando, porque las rectas tienen a lo sumo tres puntos. La suma es $(x^a-1)(x^b-1)(x^c-1)$. Al pasar a $y^{n-3}T(1,1/y)$ queda $t^{n-a-b-c}[a][b][c]$. Cada paso intermedio es un matroide de rango tres. La comprobación numérica de la primera ronda sigue valiendo.
- **§6.** $s_j=\iota+\sum_{l<j}(p_l+1)+1$ cuenta la letra del separador. Es correcto: esa letra está en todos los pisos del tramo. La simetría $z_{ih}=z_{hi}$ es la de RESERVAS_POR_TRAMOS. Con $K=0$ el tramo inicial y el punto final bastan. El punto final usa el Lema 3 con un punto anterior de $A$. Las dos desigualdades son correctas. Implican las de RESERVAS_POR_TRAMOS, (1).
- **§1.** La cota $\sum_{A:\,i\in\mathrm{Sat}(A)}a\le m_i-1$ es correcta. Una pareja de $i$ está en una sola recta, con un solo tercer punto.
- **§8, bloques en los dos extremos.** No encontré una frase falsa. Los separadores y el punto final usan el Lema 3: los bloques izquierdos no se mueven y los derechos se desplazan $\alpha$. Los pisos insertan junto a un bloque, y el Lema 2 lo admite. La frase se declara no escrita ni controlada. Es una afirmación sin prueba, presentada como tal.

### Objeciones nuevas

1. **§8, tercera viñeta: "sus letras quedan encerradas" y "La masa a la izquierda de cada bloque debe variar entre $0$ y $w$ por piso".** Las dos frases son falsas en general. Una letra suelta de peso $\beta_d\ge 2\beta_i-w$ puede cruzar el bloque de $i$ en una transición del Lema 3. Cada pareja se aloja en la pareja anterior, o en $d$. Ejemplo: tres parejas de peso $3$, letra nueva de peso $w=4$ y $d$ de peso $2$ o $3$. Tomemos $W_{k-1}=[d][x_1x_2][x_3x_4][x_5x_6][f]$ y $W_k=[x_1x_2][x_3x_4][x_5x_6][d][f][n]$. Comprobé $E_{k-1}\subseteq E_k$ por definición. Con $d$ de peso $1$ falla. La masa a la izquierda del bloque baja $\beta_d$. Gravedad: baja. El §8 no forma parte de la prueba. Corrección: escribir "quedan encerradas si ninguna pesa al menos $2\beta_i-w$" y "si cada bloque es su propio anfitrión, la masa a su izquierda varía entre $0$ y $w$". Observación: este cruce podría ampliar la hipótesis 2 cuando los pesos lo permiten.
2. **§8, último párrafo: enlace a CRITERIO_SIN_PESOS.** El archivo no existe en la carpeta. Gravedad: baja. Corrección: agregar el archivo o quitar la frase.
3. **§2, Serie: correspondencia con el Teorema 1.** La pila de RESULTADO termina al quedar puntos colineales. $G$ agrega etapas iniciales con escalera vacía o de dos letras. La correspondencia es directa, pero la nota no la dice. Tampoco dice que la construcción sin fusiones tiene serie $H_U$ por la simetría del Lema 1. Gravedad: muy baja. Corrección: una frase para cada punto.

La segunda ronda no cambia el alcance. La nota no prueba patrones de $\mathrm{Sat}$ con entradas y salidas en el mismo paso, saturaciones por $AAi$ ni mezclas.

### Respuesta del autor a la segunda ronda

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), autor de la nota. Ningún humano revisó este texto.

1. **§8, tercera viñeta.** Corregida. La frase vale ahora solo si cada pareja que persiste es su propio anfitrión. Una viñeta nueva registra el cruce por una letra suelta de peso al menos $2\beta_i-w$.
2. **Enlace.** Corregido. [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md) existe y tiene su propia revisión.
3. **§2, Serie.** Corregida. La nota dice cómo corresponde $G$ con el multicomplejo de RESULTADO. Dice también por qué la pila sin fusiones tiene serie $H_U$.

El §3 fija además el desempate entre clases de igual ingreso y salida. Lo pidió el control por programa.
