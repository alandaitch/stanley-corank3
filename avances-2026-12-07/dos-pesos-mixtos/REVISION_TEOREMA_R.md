Ningún humano revisó este texto.

# Revisión independiente del Teorema R

9 de diciembre de 2026. Claude Opus 5.5, a pedido de Alan Daitch.

Revisé [TEOREMA_R.md](TEOREMA_R.md), §1 a §8. Leí este contexto:

- [SEGMENTOS.md](SEGMENTOS.md): §1, §2 (DS′), §3 (Teorema S), §6 (Proposición E), §8 (Teorema P) y §10;
- [TEOREMA_P_MAS.md](TEOREMA_P_MAS.md): §1, §3 (salida y acceso), §7 (Lema O) y §11;
- [BANDAS.md](BANDAS.md): §2 (Lema F), §3 (Conjetura F′), §4 (DS″) y §5 (Teorema S″);
- [CUADRADOS_UNO_TRES.md](CUADRADOS_UNO_TRES.md): §1 (marco y reglas locales);
- [REVISION_TEOREMA_P_MAS.md](REVISION_TEOREMA_P_MAS.md): §4.3 (rangos de control de P+).

No leí `segmentos/reduccion_r.py` ni sus registros. Escribí mis programas desde el texto de la nota. Están en [revision_r/](revision_r/).

## Veredicto

**Las pruebas son correctas. La nota está incompleta.**

- El Teorema R vale. El Lema de frente, el Lema E y la Proposición R1 valen. Los dos corolarios valen.
- No encontré errores en las pruebas.
- La §5 no tiene la tabla de cobertura. La §6 tiene una marca sin llenar (O1).
- La §6 describe mal la parte 3 del residuo (O2). Con $n = 9$ y $m = 9$, doce de sus vectores tienen $H = 1$. Propongo dos formas cerradas de (E). Propongo un criterio exacto para los vectores saturados por punto.
- La condición (F) mira el peor caso (O3). Con la salida real de la construcción, el residuo baja de 333 a 257 vectores. Sin construcción, baja de 478 a 342.
- O4 a O14 son de alcance y de redacción.

Cifras clave:

- Lema E: coincide con una búsqueda exacta en 525.448 casos, con $N \le 6$ y $m \le 12$.
- Fórmula de $\operatorname{acc}(F)$: coincide con la columna construida en 2.281 columnas, con $m \le 40$.
- Cobertura con construcción: 52.628 vectores del modelo por punto. 52.295 cumplen la hipótesis R. El residuo tiene 333.
- Construcciones: 198.074 $F$ admitidas, cada una con dos elecciones. Las 396.148 cuadrículas pasaron tres verificadores, para todo $w \ge a$.
- Residuo: DS′ resolvió 332 de 333 vectores. Falló solo en $(5,11,0,10,0,5)$, el contraejemplo de SEGMENTOS, §10. DS″ lo resolvió.
- Rangos de la §8 sin construcción: 103.890 vectores. El residuo tiene 478. DS′ resolvió 475.
- DS′ falló en $(7,11,0,14,0,7)$, $(7,11,1,15,0,5)$ y $(7,11,0,16,0,3)$. DS″ resolvió los tres.
- Criterio con $d = 0$ de O2: coincide en 663 vectores de los rangos de la nota. Coincide en 4.984 con $nm \le 150$.
- Los tres vectores pedidos dan lo que dice la nota.

## Qué revisé

Revisé cada afirmación a mano. Después la controlé con un programa propio.

| Parte | Resultado |
|---|---|
| §1, fórmula de $\operatorname{acc}(F)$ | Correcta. Revisé $v = 0$, $v = 1$ con $z \le 1$ o $z \ge 2$, y $v \ge 2$. |
| §1, $O(N, m, T)$ e hipótesis R | Correctas. La hipótesis depende solo del vector. |
| Teorema R, paso 1 | Correcto. Las tres ramas cubren todo caso: $H + V' \ge 1$; $H = V' = 0$ con $T \ge 1$; $H = V' = T = 0$. |
| Teorema R, pasos 2 a 4 | Correctos. El conteo es el de DS′ con $es = ew = g_\ell = 0$. La única regla nueva es $R_{p-1}$ frente a $F$. |
| Lema de frente | Correcto. Usa la regla de la última columna de la solución de $N$ columnas. |
| Observación de la §2 | Correcta. "$c$ máximo" sobra (O12). |
| Lema E | Correcto en sus dos sentidos. |
| Uso del Lema E | Correcto: $W = \Delta - z$. |
| Valores de $O$ | Correctos. La frase para $m$ par es vaga (O7). |
| Proposición R1 | Correcta en los tres casos. |
| Corolario R1 | Correcto. Enuncia solo el caso 1 (O10). |
| Corolario R | Correcto. La columna libre tiene $c' = c$ ternas. Vale $c \le V_3 \le L_3(T)$ y $3c \le m$, como pide el Teorema S. |
| §5 | Incompleta (O1). |
| §6 | La parte 3 es inexacta (O2). Las afirmaciones sobre DS′ y DS″ valen. Nombra uno de los cuatro fallos de DS′ en sus rangos (O14). |
| §7 | Correcta. "Modo plano" no está definido (O9). |
| §8 | No la ejecuté: usa `reduccion_r.py`. |

**Casos borde.** Los revisé a mano y en la cobertura.

- $m$ chico. Con $m = 3$ el modelo no tiene vectores con $C \ge 1$ y $V_3 \ge 1$. Con $m = 4$ vale $\lfloor m/3 \rfloor = 1$, y las $F$ tienen acceso 0 o 1. La cobertura empieza en $m = 4$.
- $v = 1$ con $z \le 1$. La fila $3c$ es la $a$ de la vertical. La fila $3c + 3$ no existe. El acceso es $\infty$, como da la fórmula.
- $T = 0$. La regla de $R_{p-1}$ frente a $F$ no pide nada. Con $H = V' = 0$ actúa la rama de solo cuadrados. Si no, actúa P+, que no pide $V_3 \ge 1$.
- $H = V' = 0$. La rama P resolvió 5.118 construcciones. La rama de solo cuadrados resolvió 1.508.
- $p = 1$ frente a $p \ge 2$. Con $n \ge 5$ vale $p \ge 2$, y P no usa $k_q \le N - 1$. Con $n = 3$ la construcción falla en 29 casos (O13).

## Observaciones

### O1. Falta la tabla de cobertura (hueco)

La §5 tiene la marca `COBERTURA_PENDIENTE`. La §6 tiene la marca `RESIDUO_VERTICALES`. El resumen afirma tres hechos sin cifras en el texto:

- pocos vectores quedan fuera de la hipótesis R;
- cada $F$ admitida dio una cuadrícula verificada;
- DS′ o DS″ resolvió todo el residuo.

Cambio propuesto: agregar la tabla de la §5. Mis cifras están en "Control computacional". Para $n = 7$ y $m = 9$, la marca de la §6 vale 19.

### O2. La parte 3 del residuo está mal descrita (error, fuera de las pruebas)

La §6 dice: "$m$ impar, $H = 0$ y muchas verticales". Con $n = 7$ y $m = 9$ hay 19 vectores. Todos tienen $H = 0$. No todos tienen muchas verticales: $(7,9,0,10,3,5)$ tiene $V = 3$. Los 19 cumplen $V_3 \in \{4, 5\}$ y $2C + V + V_3 = 28$.

Con $n = 9$ y $m = 9$, el residuo sin las partes 1 y 2 tiene 26 vectores. Doce tienen $H = 1$, por ejemplo $(9,9,1,8,16,4)$. Ese rango está en la §8 de la nota (`residuo_ds 9 3 9`).

**Formas cerradas de (E).** Sean $\mu = (m-1)/2$, $B = 2C + V'$ y $W = \Delta - z$.

- Con $m$ impar y $T \le N$: (E) equivale a $W \ge 0$ y $B + T \le N\mu$. Es decir: $z \le \Delta$ y $c + v \ge 2C + V + V_3 - N\mu$.
- Con $m$ par, $m \ge 6$ y $T \le 2N$: (E) equivale a $W \ge 0$, es decir, a $z \le \Delta$.

Prueba. En el primer caso vale $O = N - T$. Entonces $W \ge O - 2H$ equivale a $B + T \le N\mu$. En el segundo caso vale $O = T \bmod 2$. $W$ tiene la paridad de $T$. Luego $W \ge 0$ da $W \ge O$.

**Saturación por punto.** Con $m$ impar, cada $q$ cumple $k_q + v_q + x_q \le \mu$. Sea $d = n\mu - (2C + V + V_3)$. Entonces $d \ge 0$. Con $T \le N$, (E) pide $c + v \ge \mu - d$.

**Criterio con $d = 0$.** Sea $m \ge 5$ impar, con $d = 0$ y $\Delta \ge 2$. La hipótesis R vale si y solo si $V \ge \mu - 1$ y, con $m \ge 9$, $V_3 \le 3$.

Prueba. Vale $\Delta = n - 2H - V_3$. Luego $V_3 \le n - 2$ y $T < N$. Por la forma cerrada, (E) pide $c + v \ge \mu$. Con $3c + 2v + z = 2\mu + 1$ queda $c + z \le 1$. Las $F$ posibles son $(0, \mu, 1)$ y $(1, \mu - 1, 0)$. La primera tiene acceso 1. La segunda tiene acceso 2, o $\infty$ con $m = 5$. Con $v \le V$ y (F) sale el criterio.

Consecuencias:

- En los rangos de la nota, la parte 3 cumple $m \ge 9$, $d = 0$ y $V_3 \ge 4$. Por el criterio, todo vector así no saturado, con $\Delta \ge 2$, es parte 3. Con $n = 7$ da $H = 0$, pues $\Delta = 7 - 2H - V_3 \ge 2$. Con $n = 9$ admite $H = 1$.
- Los 26 vectores de la parte 3 con $n = 9$ y $m = 9$ cumplen el criterio.
- Con $d = 0$, los vectores con $V \le \mu - 2$ también son residuo. Ejemplo saturado: $(7,9,0,12,1,3)$.
- Controlé el criterio en los rangos de la nota. Coincide en los 663 vectores con $d = 0$ y $\Delta \ge 2$.
- Con $nm \le 150$ coincide en 4.984 vectores, también fuera de esos rangos. El residuo con $d = 0$ no se achica: con $n = 11$ y $m = 13$ tiene 372 vectores.
- En esos rangos, el residuo con $d = 1$ y $\Delta \ge 2$ tiene 14 vectores. Diez tienen $C = p\mu + 1$. Los otros cuatro tienen $m = 11$ y $V = 0$.
- El residuo con $d \ge 2$ tiene 2 vectores. Los dos tienen $C = p\mu + 1$.
- Fuera de esos rangos, con $nm \le 150$, miré las capas $d = 1, 2, 3$. Con $d = 1$ aparece residuo no saturado, como $(9,11,0,18,0,8)$. Con $d = 2$ y $d = 3$, todo el residuo cumple $C \ge p\mu + 1$. Un vector tiene $C = p\mu + 2$: $(9,15,0,30,0,1)$, del exceso de SEGMENTOS, §7.

Cambio propuesto:

- Agregar las dos formas cerradas a la §3, junto a "Valores de $O$".
- Describir la parte 3 así: "$m \ge 9$ impar, $C \le p\mu - 2$, $d = 0$ y $V_3 \ge 4$".
- Agregar el criterio con $d = 0$ a la §6. Es un paso hacia la fórmula cerrada que pide la nota.
- Proponer en la §6 esta conjetura, en lugar de la Conjetura E′: con $\Delta \ge 2$, el residuo tiene $m$ impar y cumple $d \le 1$ o $C \ge p\mu + 1$. Vale en los rangos de la nota. Con $m$ impar, $d \le 3$ y $nm \le 150$, también vale.

### O3. La condición (F) mira el peor caso (alcance)

El Lema de frente prueba más de lo que usa. Las $2a$ de $R$ están en las filas $3b$ con $b < e = c_R + \gamma_R$. Basta $e \le \operatorname{acc}(F)$. La condición (F) acota $e$ por $\min(\lfloor m/3 \rfloor, T)$. Esa cota se alcanza con $e > 0$ en 238.048 de mis 396.148 construcciones. En las demás, $e$ vale 0 o queda debajo de la cota.

Ejemplo: $(7,9,0,2,19,5)$. Ninguna $F$ es admitida. Dos $F$ cumplen (E): $(0,4,1)$ y $(1,3,0)$. Sus accesos son 1 y 2. Las dos violan (F). Con las dos, la construcción canónica da $e = 1$. Las dos cuadrículas pasan los tres verificadores.

En el residuo de mis rangos, 76 de 333 vectores pasan así. Son los 19 de la parte 3 y 57 con $\Delta \le 1$. En los rangos sin construcción pasan 136 de 478: los 52 de la parte 3 y 84 con $\Delta \le 1$. Ningún vector de la clase saturada con $\Delta \ge 2$ pasa.

Cambio propuesto: agregar un Teorema R′. Hipótesis: $F$ cumple (E), y la solución de P o P+ cumple $c_R + \gamma_R \le \operatorname{acc}(F)$. La prueba es la misma. La hipótesis deja de ser cerrada, pero se calcula. Con R′ el residuo baja de 333 a 257. Sin construcción, baja de 478 a 342. La parte 3 desaparece en todos los rangos de la nota.

### O4. Los perfiles del Lema E salen del modelo por punto (alcance)

El Lema E da perfiles con $h + 2k + 2v + 3x \le m$. No da $k \le C$, $h \le H$ ni $k + h \le N - 1$. En mis rangos, 164.611 de los 198.074 perfiles construidos violan alguna de esas cotas. La prueba sigue valiendo:

- P+ pide solo la capacidad por punto y las sumas. No usa $k_q + h_q \le n - 1$ (TEOREMA_P_MAS, §1, frase final).
- P no usa $k_q \le N - 1$ con $p \ge 2$ (SEGMENTOS, §8, "Alcance de las hipótesis").

La revisión de P+ recorrió todo perfil sin la cota $k + h \le n - 1$ en dos rangos: $n = 4$ con $m \le 9$, y $n = 6$ con $m = 6$ (REVISION_TEOREMA_P_MAS, §4.3). Mis perfiles violan esa cota 82.644 veces con $N = 4$ y $m \le 12$. La violan 35.963 veces con $N = 6$ y $m \le 9$. Todas esas construcciones pasaron.

Cambio propuesto: decir en el paso 1 que los perfiles pueden salir del modelo por punto. Citar la frase final de la §1 de P+. Citar el "Alcance de las hipótesis" de P, además del Paso 4.

### O5. La familia saturada incluye $C = p\mu + 1$ (redacción)

Con $C = p\mu + 1$ la hipótesis R falla siempre. Hacen falta $2C > N\mu$ doses, y cada caja admite a lo sumo $\mu$. Es coherente con la Proposición E. Sin unidades de $G_T^0$ y con $w > 3a$, ese $C$ exige la unidad $(n-3,0,0)$. Los dos fallos de DS′ de la §6 tienen $C = p\mu + 1$: $16 = 3 \cdot 5 + 1$ y $21 = 4 \cdot 5 + 1$.

La frase "con $C = p\mu$, cada par lleva $\mu$ cuadrados" vale solo sin cadena es. Con $es = 1$ vale $\sum_k s_k = C - 1$.

Con $C \in \{p\mu - 1, p\mu\}$, la hipótesis R cubre casi toda la familia. Con $n = 7$ y $m \le 11$ impar cubre 360 de 404 vectores. Con $C = p\mu + 1$ no cubre ninguno de 20.

Cambio propuesto: separar $C = p\mu + 1$ en la definición de la familia. Decir que los dos ejemplos de la §6 son de ese tipo. Agregar "sin cadena es" a la frase sobre $\mu$ cuadrados.

### O6. La traba de la §6 (redacción)

La nota dice: "Con $m$ impar, una caja sin unos ni treses pierde una celda." La condición exacta es más amplia. Pierde una celda toda caja sin unos con una cantidad par de treses.

Cambio propuesto: "Con $m$ impar, pierde una celda toda caja sin unos y con $t$ par."

### O7. Valores de $O$ (redacción)

La nota dice: "Si $m$ es par y $m \ge 6$, vale $O = T \bmod 2$ cuando los treses caben de a dos." La condición no está definida. Con $m = 10$ y $T = 2N + 2$ vale $O = 2$.

Cambio propuesto: dar la regla exacta. Una caja es mala si $t$ y $m$ tienen distinta paridad. Sea $M = \lfloor m/3 \rfloor$. Sean $M_i$ el mayor impar $\le M$ y $M_p$ el mayor par $\le M$. Con $j$ cajas de $t$ impar se alcanzan las sumas $T \equiv j \pmod 2$ con $j \le T \le j M_i + (N - j) M_p$. Si $m$ es par, $O$ es el menor $j$ factible. Si $m$ es impar, $O$ es $N$ menos el mayor $j$ factible. Controlé esta regla contra la programación dinámica y la fuerza bruta.

### O8. Notación sobrecargada (redacción)

- $T$ nombra el conjunto de puntos y la cantidad $V_3 - c$. El Lema de frente lo usa para las ternas de la solución de $N$ columnas.
- $N$ nombra a $n - 1$. En CUADRADOS_UNO_TRES nombra al matroide.
- $A$ y $W$ nombran, en el Lema E, los unos y el espacio libre. En CUADRADOS_UNO_TRES valen $ma$ y $nw$.
- $F$ nombra la columna libre y la condición (F). En P y P+ nombra un tipo de par. En BANDAS nombra una cara. P+ y BANDAS tienen además un Lema F.

Cambio propuesto: usar $\tau = V_3 - c$. Usar otras letras para las cajas del Lema E. Llamar "columna libre" a $F$ en el texto.

### O9. "Modo plano" (redacción)

La §7 dice: "En modo plano no hace falta". El término no aparece en otra nota.

Cambio propuesto: "No hace falta: el Lema de frente vale para el orden de P y P+."

### O10. El Corolario R1 enuncia solo el caso 1 (redacción)

La Proposición R1 tiene tres casos. El Corolario R1 usa solo el primero. El resumen nombra el segundo. Los tres dan Stanley por el Corolario R.

Cambio propuesto: enunciar el Corolario R1 con los tres casos. Agregar su prueba: Proposición R1 y Corolario R.

### O11. La prueba del Corolario R (redacción)

La nota dice: "El resto sigue como en el corolario del Teorema P+." Ese corolario arma los perfiles desde la configuración. Aquí no hace falta: la hipótesis R es del vector. Solo queda la parte final del Teorema S.

Cambio propuesto: "El Teorema S da Stanley, pues $C \ge 1$ y $V_3 \ge 1$. La columna libre tiene $c' = c \le V_3$ ternas, con $3c \le m$."

### O12. Detalles menores (redacción)

- Observación de la §2: "$c$ máximo" sobra. Con $v \ge 3$ vale $\operatorname{acc}(F) = c + 1 \le \lfloor m/3 \rfloor - 1$ para todo $c$.
- Prueba del Lema E, parte "si": falta la razón de "Vale $O < \infty$". La razón es $W \ge O - A$, con $W$ finito.
- Lema de frente: con $g = 1$, conviene escribir $\ell = 2s + h \ge 2 + t$.
- §6: el ejemplo $(9,11,0,21,0,3)$ está fuera de los rangos de la §5. Con $n = 9$, esos rangos llegan a $m = 9$.

### O13. Alcance de $n \ge 5$ (alcance)

La cota $n \ge 5$ hace falta en la prueba. Con $n = 3$ la construcción falla en 29 de 11.885 casos. Todos usan la rama P. Con $p = 1$, P usa $k_q \le N - 1 = 1$, y el Lema E no la da. Ejemplo: $(3,4,0,1,1,1)$ con $F = (0,1,2)$. Allí el empaque fuerza $k_q = 2$ en un punto.

Cambio propuesto: decir en la prueba que $n \ge 5$ se usa solo en la rama P.

### O14. Alcance de DS″ y residuo sin unidades (alcance)

- En los rangos de la nota, DS′ falla en cuatro vectores: $(5,11,0,10,0,5)$, $(7,11,0,14,0,7)$, $(7,11,1,15,0,5)$ y $(7,11,0,16,0,3)$. Los cuatro tienen $m = 11$, $V = 0$ y $C \ge p\mu - 1$. Tres tienen $\Delta = 0$. La §6 nombra solo $(7,11,0,16,0,3)$. DS″ resuelve los cuatro.
- La §6 dice "DS″ los resuelve". Una solución de DS″ da Stanley si $Q$ tiene un punto bueno (BANDAS, §5, corolario). Sin punto bueno, depende de la Conjetura F′. La nota lo dice solo en "Lo que falta".
- Parte del residuo no tiene solución de DS′ sin unidades de $G_Q^0$. Con construcción son 126 de los 333 vectores. Sin construcción son 178 de 478. El Teorema R da $es = ew = 0$, luego ninguna variante suya los cubre. Los demás vectores tienen una solución sin unidades.
- Con $C = p\mu + 1$ vale más. Por la Proposición E, ninguna cuadrícula sin la unidad $(n-3,0,0)$ sirve si $w > 3a$.
- Fuera de los rangos de la nota, el residuo contiene el exceso de SEGMENTOS, §7: $C \ge p\mu + 2$. Ejemplo: $(9,11,0,22,0,1)$. Allí DS′ no tiene solución: la Proposición E pide unidades fuera de $(n-3,0,0)$. z3 lo confirma en $(9,11,0,22,0,1)$ con los dos modelos. DS″ lo resuelve con $U = \{0, \dots, 6\}$ ([ds_exceso.log](revision_r/ds_exceso.log)).

Cambio propuesto: listar en la §6 los cuatro fallos de DS′. Decir en el resumen y en la §6 qué pide cada método.

- DS′ sin unidades da Stanley sin hipótesis extra.
- DS′ con es o ew usa la unidad $(n-3,0,0)$. El Lema 4 la da (SEGMENTOS, §3).
- DS″ pide un punto bueno o la Conjetura F′.

## Control computacional

Todos los programas están en [revision_r/](revision_r/). Usé como cajas negras `p_mas.resolver`, `par_constructivo.resolver_perfil`, `ds_prima.construir2`, `ds_prima.resolver2`, `ds_alineada.verificar`, `barrido.factible` y `revision_segmentos/lib_seg.py`. Para DS″ usé `bandas.resolver3`, `bandas.construir3` y `bandas.verificar3`. En las mutaciones usé además `control_cuadrados_uno_tres.verificar_patron_uniforme`. El resto es propio.

### Verificadores

Cada cuadrícula pasó tres verificadores, para todo $w \ge a$:

1. el propio, `lib_r.verifica`, escrito desde CUADRADOS_UNO_TRES, §1;
2. `lib_seg.verifica`, de la revisión de SEGMENTOS;
3. `ds_alineada.verificar`, del autor.

Mi constructor de cuadrículas coincidió con `construir2` en cada caso. Cada construcción controló además:

- la solución de $N$ columnas, como cuadrícula válida por sí sola;
- el Lema de frente: las $2a$ de $R_{p-1}$ están en las filas $3b$ con $b < e$, $e \le \min(\lfloor m/3 \rfloor, T)$ y $e \le \operatorname{acc}(F)$.

**Mutaciones.** Tomé 3.000 cuadrículas válidas del Teorema R. Permuté dos celdas distintas en 35.947 copias. Tres verificadores coincidieron en todas: el propio, `lib_seg.verifica` y `verificar_patron_uniforme` del autor. Este último reemplaza a `ds_alineada.verificar`, que pide la solución de DS′. Rechazaron 34.513 copias y aceptaron 1.434 ([neg_mutar.log](revision_r/neg_mutar.log)).

### Lema E y $O(N, m, T)$

[revision_r/lema_e.py](revision_r/lema_e.py), registro [lema_e.log](revision_r/lema_e.log).

- $O$ por programación dinámica, por la regla de O7 y por fuerza bruta: coinciden en los 606 casos con $N \le 6$, $m \le 12$ y $T \le N\lfloor m/3 \rfloor + 1$.
- La regla de O7 coincide con la programación dinámica en 5.346 casos más. Recorrí $N \le 12$ y $m \le 20$. Programa [regla_O.py](revision_r/regla_O.py), registro [regla_O.log](revision_r/regla_O.log).
- Criterio del Lema E frente al conjunto exacto de sumas alcanzables con $N$ cajas. Recorrí todo $A \le Nm + 1$, $B \le \lfloor Nm/2 \rfloor + 1$ y $T \le N\lfloor m/3 \rfloor + 1$. Coinciden en los 525.448 casos: 92.465 con empaque y 432.983 sin empaque.
- En cada caso con empaque, la construcción de la prueba dio cajas válidas. Usé elecciones canónicas y al azar: 184.930 empaques.

### Fórmula del acceso

[revision_r/acceso.py](revision_r/acceso.py), registro [acceso.log](revision_r/acceso.log). Para toda $F$ con $m \le 40$, la fórmula coincide con la definición sobre la columna construida. Son 2.281 columnas: 287 con acceso $c$, 1.955 con $c + 1$ y 39 con $\infty$. La Observación de la §2 vale en todas.

### Formas cerradas de (E)

[revision_r/forma_E.py](revision_r/forma_E.py), registro [forma_E.log](revision_r/forma_E.log). Las dos formas de O2 coinciden con (E) en 2.214.521 casos. Recorrí $N \le 12$ par, $3 \le m \le 16$ y todo $H$, $B$ y $T$ del caso.

### Cobertura

[revision_r/cobertura.py](revision_r/cobertura.py), registros `cob_*.log` y `res_*.log`. Recorrí todo $(H, C, V, V_3)$ con $C \ge 1$, $V_3 \ge 1$ y $\Delta \ge 0$. `barrido.factible` y el modelo de `lib_seg` coincidieron candidato por candidato en 31 pares $(n, m)$. Con $n = 7$ y $m = 11$ usé solo el segundo.

Mis rangos son los de la §8 de la nota. Con construcción: $n = 5$ y $m \le 12$, $n = 7$ y $m \le 9$, $n = 9$ y $m \le 7$. Solo hipótesis R y residuo: $n = 5$ y $m = 13$, $n = 7$ y $m \in \{10, 11\}$, $n = 9$ y $m \in \{8, 9\}$, $n = 11$ y $m \le 7$.

En los rangos con construcción, armé la solución con cada $F$ admitida. Lo hice dos veces: con elecciones canónicas y con empaque y reparto de doses al azar. Verifiqué cada cuadrícula.

| $n$ | $m$ | vectores | con hipótesis R | residuo | $\Delta \le 1$ | saturado, $\Delta \ge 2$ | otros | $F$ admitidas | construcciones |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 4 | 27 | 27 | 0 | 0 | 0 | 0 | 44 | 88 |
| 5 | 5 | 152 | 147 | 5 | 4 | 1 | 0 | 358 | 716 |
| 5 | 6 | 441 | 441 | 0 | 0 | 0 | 0 | 1.109 | 2.218 |
| 5 | 7 | 950 | 933 | 17 | 14 | 3 | 0 | 2.644 | 5.288 |
| 5 | 8 | 1.730 | 1.706 | 24 | 24 | 0 | 0 | 5.856 | 11.712 |
| 5 | 9 | 2.644 | 2.623 | 21 | 16 | 5 | 0 | 9.315 | 18.630 |
| 5 | 10 | 3.846 | 3.823 | 23 | 23 | 0 | 0 | 15.705 | 31.410 |
| 5 | 11 | 5.261 | 5.207 | 54 | 51 | 3 | 0 | 24.738 | 49.476 |
| 5 | 12 | 6.897 | 6.897 | 0 | 0 | 0 | 0 | 33.999 | 67.998 |
| 5 | 13 | 8.720 | 8.672 | 48 | 48 | 0 | 0 | 47.531 | — |
| 7 | 4 | 54 | 54 | 0 | 0 | 0 | 0 | 87 | 174 |
| 7 | 5 | 343 | 339 | 4 | 4 | 0 | 0 | 907 | 1.814 |
| 7 | 6 | 1.217 | 1.217 | 0 | 0 | 0 | 0 | 3.416 | 6.832 |
| 7 | 7 | 3.060 | 3.030 | 30 | 24 | 6 | 0 | 9.494 | 18.988 |
| 7 | 8 | 6.303 | 6.265 | 38 | 38 | 0 | 0 | 23.523 | 47.046 |
| 7 | 9 | 11.080 | 11.011 | 69 | 37 | 13 | 19 | 39.254 | 78.508 |
| 7 | 10 | 17.634 | 17.566 | 68 | 68 | 0 | 0 | 72.160 | — |
| 7 | 11\* | 25.889 | 25.692 | 197 | 148 | 23 | 26 | 122.759 | — |
| 9 | 4 | 78 | 78 | 0 | 0 | 0 | 0 | 127 | 254 |
| 9 | 5 | 535 | 531 | 4 | 4 | 0 | 0 | 1.464 | 2.928 |
| 9 | 6 | 2.094 | 2.094 | 0 | 0 | 0 | 0 | 6.232 | 12.464 |
| 9 | 7 | 5.916 | 5.872 | 44 | 35 | 9 | 0 | 19.802 | 39.604 |
| 9 | 8 | 13.317 | 13.260 | 57 | 57 | 0 | 0 | 53.040 | — |
| 9 | 9 | 25.498 | 25.432 | 66 | 19 | 21 | 26 | 95.259 | — |
| 11 | 4 | 102 | 102 | 0 | 0 | 0 | 0 | 167 | — |
| 11 | 5 | 725 | 721 | 4 | 4 | 0 | 0 | 2.014 | — |
| 11 | 6 | 3.001 | 3.001 | 0 | 0 | 0 | 0 | 9.128 | — |
| 11 | 7 | 9.004 | 8.966 | 38 | 34 | 4 | 0 | 31.495 | — |
| total | con construcción | 52.628 | 52.295 | 333 | 274 | 40 | 19 | 198.074 | 396.148 |
| total | solo residuo | 103.890 | 103.412 | 478 | 378 | 48 | 52 | 433.553 | — |
| total | todos | 156.518 | 155.707 | 811 | 652 | 88 | 71 | 631.627 | 396.148 |

\* Solo el modelo por punto de `lib_seg`. `barrido.factible` no terminó $m = 11$ en 45 minutos. Programa [residuo_dp.py](revision_r/residuo_dp.py), registro [res_dp_n7_m10-11.log](revision_r/res_dp_n7_m10-11.log). Con $m = 10$, los dos modelos dieron los mismos 17.634 vectores y el mismo residuo.

Las 396.148 construcciones pasaron. Usaron P+ 389.522 veces, P 5.118 veces y la rama de solo cuadrados 1.508 veces. El peor caso $e = \min(\lfloor m/3 \rfloor, T) > 0$ apareció en 238.048.

**Residuo con $m$ par.** En todos mis rangos solo tiene vectores con $\Delta \le 1$. La forma cerrada de O2 lo hace esperable: con $m$ par, (E) solo pide $z \le \Delta$.

**Familia saturada.** [revision_r/saturados.py](revision_r/saturados.py), registro [saturados.log](revision_r/saturados.log). Cuenta la hipótesis R según $C - p\mu$, con $m$ impar y toda holgura:

| $n$ | $m$ impar | $C = p\mu - 1$ | $C = p\mu$ | $C = p\mu + 1$ |
|---|---|---|---|---|
| 5 | $\le 13$ | 169 R, 8 residuo | 45 R, 15 residuo | 0 R, 4 residuo |
| 7 | $\le 11$ | 268 R, 17 residuo | 92 R, 27 residuo | 0 R, 20 residuo |
| 9 | $\le 9$ | 173 R, 8 residuo | 55 R, 19 residuo | 0 R, 12 residuo |

**Saturación por punto.** [revision_r/conteo_punto.py](revision_r/conteo_punto.py), registro [conteo_punto.log](revision_r/conteo_punto.log). Recorre $m$ impar y $\Delta \ge 2$, en los rangos de la §8 de la nota. Todo vector cumple $d \ge 0$. El criterio con $d = 0$ de O2 coincide en los 663 vectores con $d = 0$.

| $n$ | $m$ impar | $d = 0$ | $d = 1$ | $d \ge 2$ |
|---|---|---|---|---|
| 5 | $\le 13$ | 134 R, 10 residuo | 296 R, 2 residuo | 15.555 R |
| 7 | $\le 11$ | 224 R, 76 residuo | 489 R, 9 residuo | 36.191 R, 2 residuo |
| 9 | $\le 9$ | 152 R, 53 residuo | 287 R, 3 residuo | 29.478 R |
| 11 | $\le 7$ | 10 R, 4 residuo | 18 R | 9.264 R |

**Criterio con $d = 0$, fuera de los rangos.** [revision_r/criterio_d0.py](revision_r/criterio_d0.py), registro [criterio_d0.log](revision_r/criterio_d0.log). Recorre $n, m \ge 5$ impares con $nm \le 150$, solo con $d = 0$ y $\Delta \ge 2$. El criterio coincide en los 4.984 vectores del modelo: 3.351 con hipótesis R y 1.633 de residuo.

**Capas de $d$, fuera de los rangos.** [revision_r/capas_d.py](revision_r/capas_d.py), registro [capas_d.log](revision_r/capas_d.log). Recorre $m$ impar, $\Delta \ge 2$ y $nm \le 150$, con $d$ fijo.

| $d$ | Con hipótesis R | Residuo, $C \le p\mu - 2$ | Residuo, $C \in \{p\mu - 1, p\mu\}$ | Residuo, $C = p\mu + 1$ | Residuo, $C \ge p\mu + 2$ |
|---|---|---|---|---|---|
| 1 | 7.514 | 64 | 72 | 87 | 5 |
| 2 | 10.949 | 0 | 0 | 41 | 1 |
| 3 | 14.627 | 0 | 0 | 15 | 0 |

**Perfiles fuera del modelo.** [revision_r/perfiles.py](revision_r/perfiles.py), registro [perfiles.log](revision_r/perfiles.log). De los 198.074 perfiles del Lema E, 164.611 violan $k \le C$, $h \le H$ o $k + h \le N - 1$. Con $N = 8$ y $m \le 7$ ninguno viola $k + h \le N - 1$.

### Residuo con DS′

[revision_r/residuo_ds.py](revision_r/residuo_ds.py), registros [ds_residuo_a.log](revision_r/ds_residuo_a.log) y [ds_residuo_b.log](revision_r/ds_residuo_b.log). Para cada vector del residuo corrí dos modelos de DS′ con z3: `resolver2` del autor y `resuelve_ds` de `lib_seg`. Los dos coincidieron en los 333 vectores. Verifiqué cada solución de `resolver2` con los tres verificadores. Verifiqué cada solución de `lib_seg` con el propio y con `lib_seg.verifica`.

| Clase | Vectores | DS′ resuelve | DS′ sin solución |
|---|---|---|---|
| $\Delta \le 1$ | 274 | 273 | 1: $(5,11,0,10,0,5)$ |
| saturado, $\Delta \ge 2$ | 40 | 40 | 0 |
| otros | 19 | 19 | 0 |

DS″ (`bandas.resolver3`) resolvió $(5,11,0,10,0,5)$ con $U = \{0,1,2\}$. Mi verificador y `bandas.verificar3` aceptaron la cuadrícula con esas unidades.

**Rangos sin construcción.** Registros [ds_residuo_c.log](revision_r/ds_residuo_c.log), [ds_residuo_d.log](revision_r/ds_residuo_d.log) y [ds_residuo_e.log](revision_r/ds_residuo_e.log). Son los rangos de la §8 de la nota sin `construir`. Hice lo mismo con su residuo. La última columna sale de la prueba de R′ de O3: registros [neg_romperF_residuo_ext.log](revision_r/neg_romperF_residuo_ext.log) y [neg_romperF_residuo_n7.log](revision_r/neg_romperF_residuo_n7.log).

| Rango | Residuo | $\Delta \le 1$ | saturado, $\Delta \ge 2$ | otros | DS′ resuelve | DS′ sin solución, DS″ resuelve | sin resolver | R′ rescata |
|---|---|---|---|---|---|---|---|---|
| $n = 5$, $m = 13$ | 48 | 48 | 0 | 0 | 48 | 0 | 0 | 20 |
| $n = 7$, $m \in \{10, 11\}$ | 265 | 216 | 23 | 26 | 262 | 3 | 0 | 76 |
| $n = 9$, $m \in \{8, 9\}$ | 123 | 76 | 21 | 26 | 123 | 0 | 0 | 40 |
| $n = 11$, $m \le 7$ | 42 | 38 | 4 | 0 | 42 | 0 | 0 | 0 |
| total | 478 | 378 | 48 | 52 | 475 | 3 | 0 | 136 |

Los dos modelos de DS′ coincidieron en los 478 vectores. Los tres fallos de DS′ tienen $n = 7$ y $m = 11$ (O14). DS″ los resolvió con $U = \{0,1,2,3\}$, $\{2,3,4\}$ y $\{0,\dots,4\}$. Mi verificador y `bandas.verificar3` aceptaron las tres cuadrículas. Cada rescate de R′ pasó los tres verificadores.

**DS′ sin unidades.** [revision_r/residuo_sin_unidad.py](revision_r/residuo_sin_unidad.py), registro [ds_sin_unidad.log](revision_r/ds_sin_unidad.log). Agregué $es = ew = 0$ al modelo de `lib_seg`. Recorrí los 333 vectores del residuo con construcción. Recorrí también los 478 sin construcción: registros [ds_sin_unidad_ext.log](revision_r/ds_sin_unidad_ext.log) y [ds_sin_unidad_n7.log](revision_r/ds_sin_unidad_n7.log).

| Clase | Con construcción: con solución | Con construcción: sin solución | Sin construcción: con solución | Sin construcción: sin solución |
|---|---|---|---|---|
| $\Delta \le 1$ | 170 | 104 | 231 | 147 |
| saturado, $C \le p\mu$ | 18 | 7 | 17 | 6 |
| saturado, $C = p\mu + 1$ | 0 | 15 | 0 | 25 |
| otros | 19 | 0 | 52 | 0 |

Todo vector rescatado por R′ tiene una solución sin unidades, como pide el Teorema R.

### Vectores pedidos

Registros [ds_pedidos.log](revision_r/ds_pedidos.log) y [ejemplos.log](revision_r/ejemplos.log).

| Vector | Modelo por punto | $\Delta$ | Hipótesis R | DS′ (dos modelos) | DS″ |
|---|---|---|---|---|---|
| $(7,9,0,2,19,5)$ | sí | 2 | no | resuelve, sin unidades | no hizo falta |
| $(7,11,0,16,0,3)$ | sí | 4 | no | sin solución | resuelve, $U = \{0,\dots,4\}$ |
| $(9,11,0,21,0,3)$ | sí | 6 | no | sin solución | resuelve, $U = \{0,1,4,5\}$ |

En $(7,9,0,2,19,5)$, las dos $F$ que cumplen (E) dan una solución de DS′ sin unidades. Es el caso de O3. Los otros dos tienen $C = p\mu + 1$ (O5).

### Controles negativos

[revision_r/negativos.py](revision_r/negativos.py) y [revision_r/n3.py](revision_r/n3.py).

**Romper (F).** Tomé cada $F$ que cumple (E) y viola (F), con $n = 5$ y $m \le 9$. Son 13.416 $F$ en 4.629 vectores ([neg_romperF_n5.log](revision_r/neg_romperF_n5.log)).

- 9.792 construcciones fallan. Todas fallan por monotonía horizontal entre las columnas $n - 2$ y $n - 1$: una $2a$ de $R_{p-1}$ enfrenta una fila nula de $F$. Los tres verificadores lo detectan.
- 3.624 pasan. En todas vale $e \le \operatorname{acc}(F)$. En toda falla vale $e > \operatorname{acc}(F)$.

Ejemplo de falla: $(5,4,0,1,0,1)$ con $F = (0,0,4)$. Sobre el residuo, la misma prueba da los 76 rescates de O3 ([neg_romperF_residuo.log](revision_r/neg_romperF_residuo.log)).

**Romper (E).** Tomé cada $F$ que cumple (F) y viola (E), con $n = 5$ y $m \le 9$. Son 3.693 ([neg_romperE_n5.log](revision_r/neg_romperE_n5.log)).

- La construcción falla en las 3.693: el empaque no existe.
- La búsqueda exacta de sumas confirma que no hay empaque en las 3.693.
- En una muestra de 171, fijé esa $F$ en DS′ con $es = ew = 0$. z3 dio 117 sin solución y 54 con solución. (E) no es necesaria para DS′. Tampoco se puede quitar sin más. Ejemplo sin solución: $(5,5,0,4,1,1)$ con $F = (0,1,3)$.

**Romper $n \ge 5$.** Con $n = 3$ y $m \le 14$ ([n3.log](revision_r/n3.log)), la construcción falla en 29 de 11.885 casos. Todos usan la rama P.

## Reproducción

Desde `revision_r/`, con Python 3, z3, numpy y scipy:

```
python3 lema_e.py 6 12                    # Lema E y O(N, m, T)
python3 regla_O.py 12 20                  # regla de O7
python3 acceso.py 40                      # fórmula de acc(F)
python3 forma_E.py 12 16                  # formas cerradas de (E)
python3 cobertura.py 5 3 9 construir      # también 5 10 11, 5 12 12, 7 3 8, 7 9 9, 9 3 6 y 9 7 7
python3 cobertura.py 5 13 13 residuo      # también 7 10 10, 9 8 9 y 11 3 7
python3 residuo_dp.py 7 10 11             # n = 7, m = 11 solo con el modelo de lib_seg
python3 tabla.py                          # tabla de cobertura desde los registros
python3 residuo_ds.py 300 residuo_n5_m3-9.jsonl residuo_n7_m3-8.jsonl residuo_n9_m3-6.jsonl      # ds_residuo_b.log
python3 residuo_ds.py 300 residuo_n5_m10-11.jsonl residuo_n7_m9-9.jsonl residuo_n9_m7-7.jsonl    # ds_residuo_a.log
python3 residuo_ds.py 300 residuo_n5_m13-13.jsonl residuo_n11_m3-7.jsonl                         # ds_residuo_c.log
python3 residuo_ds.py 300 residuo_n9_m8-9.jsonl                                                  # ds_residuo_d.log
python3 residuo_ds.py 300 residuo_dp_n7_m10-11.jsonl                                             # ds_residuo_e.log
python3 residuo_sin_unidad.py 300 residuo_n5_m3-9.jsonl residuo_n5_m10-11.jsonl residuo_n7_m3-8.jsonl residuo_n7_m9-9.jsonl residuo_n9_m3-6.jsonl residuo_n9_m7-7.jsonl   # ds_sin_unidad.log
python3 residuo_sin_unidad.py 120 residuo_n5_m13-13.jsonl residuo_n9_m8-9.jsonl residuo_n11_m3-7.jsonl   # ds_sin_unidad_ext.log
python3 residuo_sin_unidad.py 120 residuo_dp_n7_m10-11.jsonl                                     # ds_sin_unidad_n7.log
python3 residuo_ds.py 300 7,9,0,2,19,5 7,11,0,16,0,3 9,11,0,21,0,3
python3 residuo_ds.py 300 9,11,0,22,0,1
python3 ejemplos.py 120 7,9,0,2,19,5 7,11,0,16,0,3 9,11,0,21,0,3
python3 saturados.py
python3 conteo_punto.py
python3 criterio_d0.py 150
python3 capas_d.py 150
python3 perfiles.py 5 4 12                # también 7 4 9 y 9 4 7
python3 negativos.py romperF 5 4 9
python3 negativos.py romperF_residuo residuo_n5_m3-9.jsonl residuo_n5_m10-11.jsonl residuo_n7_m3-8.jsonl residuo_n7_m9-9.jsonl residuo_n9_m3-6.jsonl residuo_n9_m7-7.jsonl   # neg_romperF_residuo.log
python3 negativos.py romperF_residuo residuo_n5_m13-13.jsonl residuo_n9_m8-9.jsonl residuo_n11_m3-7.jsonl   # neg_romperF_residuo_ext.log
python3 negativos.py romperF_residuo residuo_dp_n7_m10-11.jsonl                                 # neg_romperF_residuo_n7.log
python3 negativos.py romperE 5 4 9 60 0.05
python3 negativos.py mutar 3000 11
python3 n3.py 14
```

Los archivos `residuo_*.jsonl` salen de `cobertura.py` y de `residuo_dp.py`. Los programas largos corrieron por la cola de la Mac.
