# Revisión independiente del Teorema P

8 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5, subagente distinto de la instancia autora. La revisión se hizo a pedido de Alan Daitch. Ningún humano revisó este texto.

La revisora auditó la sección "8. Teorema P" del borrador de secciones de la instancia coordinadora. El borrador estaba fuera del repositorio. Su versión corregida es la §8 de [SEGMENTOS.md](SEGMENTOS.md). Las secciones 9 y 10 quedaron fuera, a pedido. La revisora no leyó `segmentos/par_constructivo.py` ni otro programa de la instancia coordinadora. Escribió la construcción desde el texto del borrador. Usó su modelo de DS′ y su verificador de [revision_segmentos/lib_seg.py](revision_segmentos/lib_seg.py). Usó el verificador 3D de [revision_cuadrados/](revision_cuadrados/), escrito por otra instancia revisora. Sus programas y registros están en [revision_segmentos/teorema_p/](revision_segmentos/teorema_p/).

**Dictamen.** El Teorema P vale. Su prueba es correcta. No hay errores. El corolario vale con una precisión de redacción (O1). Hay nueve observaciones (O1 a O9). Ninguna cambia un enunciado.

Cifras clave:

- La construcción propia resolvió los 1.423.450 casos del borrador: $n \le 10$ par y $m \le 16$. El conteo coincide con el del borrador.
- Hubo 3.712.351 casos más, con elecciones al azar o con toda pareja posible. Ninguno falló.
- Cada cuadrícula pasó el verificador de reglas para todo $w \ge a$.
- z3 resolvió los 4.166 vectores por $q$ de un rango chico, sin usar la construcción.
- Pasaron 416 ideales 3D del corolario, en 52 espacios lineales al azar.

## 1. Errores

No hay errores. Cada paso de la prueba vale con sus hipótesis. La §2 detalla la lectura de cada paso. La §3 lista precisiones de redacción.

## 2. Lectura de la prueba

### 2.1 Paso 1 y lema de desperdicio

- La cantidad de $k_q$ impares es par, pues $\sum k_q = 2C$. Como $n$ es par, la de $k_q$ pares también. Las parejas existen.
- Vale $0 \le s_i \le S$, pues $2k_q \le m$.
- Vale $2E_i = 3X_i + D_i$. Basta sumar $\delta_q$ y $\delta_{q'}$.
- En Z, U y G, $w$ es el menor resto de $2E$ módulo 3. Como $D_i \ge 0$ y $D_i \equiv 2E_i$, vale $w \le D_i$.
- En el tipo F vale $k_q = k_{q'} = 0$. Cada $\delta_q$ es $\equiv 2$ y no negativo. Luego $D_i \ge 4$.

El programa comprobó el lema con el menor $D_i$ posible: $x_q$ máximo en cada $q$. Vale en todas las parejas de los recorridos (§4.1).

### 2.2 Movidas M1 y M2

- M1. Un par G tiene $s \ge 1$: vale $s_1 - 1 \ge 0$. Un par G tiene $E \ge 2$: vale $s_2 + 1 \le S$. Los tipos nuevos son U y Z. El desperdicio sigue en 2.
- M2. El borrador no escribe los rangos (O3). Valen igual. $E_g \ge 2$ da $s_g + 1 \le S$. Además $s_u - 1 \ge s_g \ge 1$. Los dos pares quedan de tipo Z. El desperdicio baja de 3 a 0.
- Las movidas conservan $\sum s_i$. Conservan entonces $\sum 2E_i$ y la clase de $W$ módulo 3.
- Tras M1 queda a lo sumo un par G. M1 nunca crea un par F, pues da $s \ge 1$ o tipo U.

### 2.3 Orden y regla de enfrentamiento (Pasos 4 y 5)

Todo $E_i = m - 2s_i$ tiene la paridad de $m$. Dos alturas distintas difieren en 2 o más. Este hecho sostiene la frase "Si $E' > E$, vale $E' \ge E + 2$" del Paso 5 (O5).

La regla prohíbe una $2a$ de R frente a un cero de la L siguiente. Las $2a$ de R están en la banda, en filas $r \equiv 0$. El colgante de un par G suma una $2a$ en la fila $E - 1 \equiv 1$. Los ceros de la banda de L están en filas $\equiv 2$. El riesgo está en las filas de L entre $\beta(E')$ y $E' - 1$. La tabla revisa cada transición. R tiene tipo $t$ y altura $E$. La L siguiente tiene tipo $t'$ y altura $E'$.

| $t \to t'$ | Condición del orden | Por qué vale la regla |
|---|---|---|
| U → U | $E' \ge E$ | $\beta(E') \ge \beta(E)$: la banda de R enfrenta la banda de L. |
| U → G | ninguna | La fila $\beta(E') = E' - 2$ de L es la $a$ de la vertical. |
| U → Z | ninguna | $\beta(E') = E'$: L no tiene ceros fuera de su banda. |
| U → F | ninguna | $E' = m \ge E$, luego $\beta(E') \ge \beta(E)$. |
| G → Z, F | ninguna | Banda: como U → Z, F. Colgante: enfrenta el segmento si $E' < E$, la banda si $E' > E$. |
| G → U | $E' > E$ | Banda: $\beta(E') > \beta(E)$. Colgante: $E' \ge E + 2$ lo pone en la banda de L. |
| Z, F → Z, F | ninguna | Una L de tipo Z no tiene ceros fuera de su banda. La banda de una L de tipo F llega a $m - 2$. |

$E' = E$ no ocurre tras un par G. Un par Z tiene $E' \equiv 0$. Un par F tiene $E' = m > E$. Hay a lo sumo un par G.

El orden nunca pone un par G al final. El motivo es la regla de la última columna de DS′: con colgante pide $v = z = 0$. La R de un par G tiene un cero sobre el colgante. El borrador no explicita este motivo (O6). Con $p = 1$, la disposición de F evita el problema.

Los controles negativos muestran que cada regla del orden hace falta (§4.4).

### 2.4 Paso 6

La cuenta vale. Sea $\Gamma$ la cantidad de colgantes. Las zonas tienen $\sum_i 2E_i + 2\Gamma$ celdas. Cada terna ocupa tres, cada vertical dos y cada cero suelto una. Luego $3T_{\max} = nm - 4C - W$ y $T_{\max} - V_3 = (\Delta - W)/3$. Vale $W \equiv \sum_i 2E_i \equiv \Delta$ módulo 3.

El texto cita solo los Pasos 2 y 3 para $W \le \Delta$. Con $p = 1$ y un par G, $W = 4$ viene del Paso 4 (O2).

### 2.5 Paso 7

La quita vale. Las columnas vaciadas no tienen $2a$. La columna en curso pierde $2a$ de abajo. Sus $2a$ restantes ya enfrentaban celdas no nulas. Las columnas siguientes no cambian.

Al soltar un colgante, $V_3$ baja uno. También bajan $\sum v$ y $\sum g$. Luego $V$ sigue en 0.

Hay un detalle sin escribir (O4). DS′ fija el orden de la zona: ternas, verticales, ceros y colgante. Si la quita para en la L de un par G, la vertical sube. Queda debajo de las ternas restantes. La vertical no tiene $2a$. Su cero solo puede enfrentar una $2a$ de la columna izquierda. Esa columna ya está vaciada. La regla sigue valiendo. El recorrido canónico tuvo 26.909 casos así, todos válidos.

Ejemplo de [construccion.log](revision_segmentos/teorema_p/construccion.log): $n = 4$, $m = 10$, $k = (2,2,1,1)$ y $V_3 = 6$. Los pares son G, con $s = 1$, y Z, con $s = 2$. La quita saca tres ternas. Dos salen de la columna 0 y una de la columna 1. La vertical de la columna 0 sube a las filas 0 y 1. El colgante de la columna 1 está en la fila 7. Enfrenta el segmento de la columna 2.

```
 A 2A 2A 2A
 0  A  A  A
 0  0  0  0
 0  0 2A 2A
 0  0  A  A
 0  0  0  0
 0  0 WA  A
 0 2A  W  0
WA  A WA  A
 W  0  W  0
```

### 2.6 Corolario

La prueba vale. Las rectas por $q$ cortan $T$ en conjuntos disjuntos: $2k_q + 3x_q \le m$. Los cuadrados por $q$ usan puntos de $Q$ distintos: $k_q \le n - 1$. Sin rectas $(2,1)$ ni $(1,2)$ vale $H = V = 0$. El Teorema S cierra. La redacción del enunciado necesita una precisión (O1).

## 3. Observaciones

**O1. Rectas mixtas de tres o más puntos.** El corolario dice "cuyas rectas mixtas son solo cuadrados y rectas $(1,3)$". Una recta de dos puntos $\{q, t\}$ también es mixta. Leída así, el corolario pide un cuadrado o una recta $(1,3)$ por cada par $\{q, t\}$. Corrección: "cuyas rectas mixtas de tres o más puntos son solo cuadrados y rectas $(1,3)$".

**O2. Cita del Paso 6.** El Paso 6 dice "Por los Pasos 2 y 3, $W \le \sum_i D_i$". Con $p = 1$ y un par G, el par usa la disposición de F y $W = 4$. La cota $D \ge 4$ está en el Paso 4. Corrección: "Por los Pasos 2 a 4".

**O3. Rangos de M2.** El texto da los rangos de M1, no los de M2. Corrección: agregar "Vale $s_g + 1 \le S$, pues $E_g \ge 2$, y $s_u - 1 \ge s_g \ge 1$".

**O4. La vertical en la quita.** El Paso 7 dice "La columna en curso conserva sus ternas de arriba". No dice qué pasa con la vertical de la L de un par G. Corrección: agregar dos frases.

- "En la L de un par G, la vertical sube bajo las ternas restantes."
- "Su cero solo enfrenta la columna vaciada de su izquierda."

**O5. Paridad de las alturas.** El Paso 5 dice "Si $E' > E$, vale $E' \ge E + 2$", sin motivo. El motivo es la paridad: $E_i = m - 2s_i$. Corrección: agregar "por paridad".

**O6. Casos implícitos del orden.** Faltan tres frases en el Paso 4.

- Sin par G, los pares Z y F siguen a los U en cualquier orden.
- Tras M2, el orden vuelve a la primera viñeta.
- El par G no va al final por la regla de la última columna.

El modo al azar probó órdenes al azar de Z y F, sin fallas (§4.1).

**O7. Notación.** $S = \lfloor m/2 \rfloor$ choca con la letra $S$ de la palabra del segmento. $G$ nombra un tipo y, en el Paso 6, la cantidad de colgantes. Corrección: usar $f = \lfloor m/2 \rfloor$, como en el Lema H0, y $\Gamma$ para los colgantes.

**O8. Alcance de las hipótesis.** La prueba usa $k_q \le n - 1$ solo con $p = 1$. No usa $C \ge 1$ ni $V_3 \ge 1$. La §4.5 lo confirma:

- Con $n \ge 4$, la construcción vale sin la cota $k_q \le n - 1$. Hubo 42.023 casos así, todos válidos.
- Con $n = 2$, la cota hace falta. Sin ella, el vector $(2,10,0,4,0,1)$ cumple las condiciones por $q$ con $k = (5,3)$ y $x = (0,1)$. DS′ no lo resuelve. Con $m \le 16$ hay 19 vectores así.
- Con $C = 0$ o $V_3 = 0$, la construcción vale. Hubo 33.207 casos así, todos válidos.

El enunciado no necesita cambiar. Puede agregar estas frases, útiles para otros casos.

**O9. Soluciones distintas.** El párrafo "Control" cuenta 140.221 soluciones distintas. La cifra depende de elecciones libres: parejas, M1, M2 y orden de Z y F. El modo canónico de la revisora da 117.905. Su modo al azar da 151.189. Las cifras no son comparables. Corrección: nombrar las elecciones del programa. El conteo de 1.423.450 casos coincide.

## 4. Lo que la revisión comprobó

Todas las cifras salen de los registros de [revision_segmentos/teorema_p/](revision_segmentos/teorema_p/).

### 4.1 Construcción propia

[construccion.py](revision_segmentos/teorema_p/construccion.py) implementa los Pasos 1 a 7 desde el texto. Cada paso comprueba lo que el borrador afirma:

- el lema de desperdicio, con el menor $D_i$;
- los rangos y los tipos nuevos de M1 y M2;
- a lo sumo un par G tras M1, y ningún par G al final;
- $W \le \Delta$, $W \equiv \Delta$ y la cuenta de $T_{\max}$;
- la quita completa.

Una afirmación falsa cuenta como falla. Luego el programa verifica cada solución:

- el constructor de DS′ de `lib_seg.py`, con todas sus definiciones;
- la regla de enfrentamiento;
- el vector $(0, C, 0, V_3)$ y el multiconjunto de rebajas;
- las reglas locales para todo $w \ge a$, sin unidades.

[recorrido.py](revision_segmentos/teorema_p/recorrido.py) recorre todo multiconjunto de valores $k_q$ y todo $V_3$ posible. Tiene tres modos:

- orden: parejas vecinas en la lista ordenada; elecciones fijas;
- azar: parejas, M1, M2 y orden de Z y F al azar;
- todas: toda forma distinta de armar las parejas, con las demás elecciones fijas.

| Modo | Rango | Casos | Soluciones distintas | Fallas |
|---|---|---|---|---|
| orden | $n \le 10$ par, $m \le 16$ | 1.423.450 | 117.905 | 0 |
| azar | $n \le 10$ par, $m \le 16$ | 1.423.450 | 151.189 | 0 |
| todas | $n \le 8$ par, $m \le 16$ | 695.781 | 28.277 | 0 |
| todas | $n = 10$, $m \le 14$ | 1.593.120 | 31.413 | 0 |

[fijas_z3.py](revision_segmentos/teorema_p/fijas_z3.py) cruzó 400 soluciones al azar con el modelo z3 de DS′. Fijó las incógnitas y pidió los conteos. z3 aceptó todas. Su cuadrícula coincidió con la del constructor.

### 4.2 Control cruzado con z3

[cruce_z3.py](revision_segmentos/teorema_p/cruce_z3.py) arma cada vector $(n, m, 0, C, 0, V_3)$ con solo las condiciones por $q$. z3 busca una solución de DS′ sin la construcción. Cada solución pasa el constructor, el cruce con z3 y el verificador.

| $n$ | $m$ | Vectores | Resueltos y verificados | Con colgante | Tiempo máximo |
|---|---|---|---|---|---|
| 2 | 3 a 16 | 60 | 60 | 8 | 0,2 s |
| 4 | 3 a 14 | 444 | 444 | 170 | 0,5 s |
| 6 | 3 a 12 | 807 | 807 | 486 | 1,5 s |
| 8 | 3 a 12 | 1.500 | 1.500 | 1.063 | 1,8 s |
| 10 | 3 a 10 | 1.355 | 1.355 | 1.039 | 1,6 s |
| total | | 4.166 | 4.166 | 2.766 | |

Ningún vector quedó sin solución ni sin decidir. El control confirma el enunciado del teorema por otra vía.

### 4.3 Casos borde

La tabla cuenta los casos del modo canónico con cada rasgo. El rango es $n \le 10$ par, $m \le 16$.

| Rasgo | Casos |
|---|---|
| $p = 1$ | 60 |
| $p = 1$ con par G, disposición de F | 20 |
| par Z con $s = 0$ | 166.679 |
| par U con $s = 0$ | 426.714 |
| par F ($s = 0$) | 118.131 |
| par con $E = 0$ | 371.333 |
| par con $E = 1$ | 120.489 |
| par G con $E = 2$ | 171.044 |
| par F al final | 13.448 |
| par U al final | 54.804 |
| M1 | 630.103 |
| M2 | 5.150 |
| par G entre pares U (tercera viñeta) | 39.994 |
| par G primero, seguido de pares U | 16.312 |
| par G seguido de Z | 593.365 |
| par G seguido de F | 53.328 |
| colgante soltado en la quita | 333.230 |
| quita que para en la L de un par G | 50.025 |
| vertical que sube en esa L | 26.909 |
| quita que para en la R de un par G, con colgante | 51.240 |
| sin quita: $V_3 = T_{\max}$ | 16.775 |

Cuatro rasgos tienen cero casos en los cuatro modos:

- par G seguido de una U con $E$ menor o igual: el orden lo excluye;
- dos pares U con $E$ decreciente: el orden lo excluye;
- par G al final: el orden lo excluye;
- par G seguido de un par con $E' = E + 1$: la paridad lo impide.

### 4.4 Controles negativos

[controles.py](revision_segmentos/teorema_p/controles.py) rompe una regla de la construcción. Juzga la cuadrícula solo con las reglas locales para todo $w \ge a$. El rango es $n \le 8$ par, $m \le 12$. La columna "máxima" mira la disposición máxima, sin quita.

| Control | Máxima: fallan | Todo $V_3$: fallan |
|---|---|---|
| ninguno: la construcción del borrador | 0 de 4.678 | 0 de 52.564 |
| par G al final | 2.121 de 2.121 | 23.950 de 23.950 |
| pares U con $E$ decreciente | 1.112 de 1.112 | 6.320 de 13.139 |
| par G antes de una U con $E$ menor, al final del orden | 549 de 549 | 4.809 de 6.405 |
| $p = 1$: par G con colgante | 2 de 2 | 6 de 6 |
| quita de derecha a izquierda | — | 50.607 de 52.564 |

En la disposición máxima, cada control falla en todos sus casos. Con quita, parte de los defectos desaparece. La quita vacía primero las columnas de la izquierda. La quita de derecha a izquierda falla en el 96 % de los casos. Cada regla del orden hace falta. El sentido de la quita también.

### 4.5 Hipótesis

[extras.py](revision_segmentos/teorema_p/extras.py) prueba las hipótesis de O8.

| Control | Rango | Casos | Resultado |
|---|---|---|---|
| $C = 0$ o $V_3 = 0$ | $n \le 10$ par, $m \le 14$ | 33.207 | todos válidos |
| algún $k_q > n - 1$, con $k_q \le \lfloor m/2 \rfloor$ | $n = 4, 6$ con $m \le 16$; $n = 8$ con $m \le 14$ | 42.023 | todos válidos |
| $n = 2$, algún $k_q \ge 2$ | $m \le 16$ | 181 vectores | 19 sin solución de DS′ |

Los 19 vectores sin solución quedan fuera del rango del teorema. El menor es $(2,4,0,1,0,1)$, con $k = (2,0)$ y $x = (0,1)$. Ninguno es realizable: con $n = 2$ vale $k_q \le 1$.

### 4.6 Ideales 3D del corolario

[ideales_p.py](revision_segmentos/teorema_p/ideales_p.py) arma espacios lineales al azar con $|Q|$ par. Sus rectas mixtas de tres o más puntos son solo cuadrados y rectas $(1,3)$. Cada espacio admite rectas puras en $Q$ o en $T$ con probabilidad 1/2. El programa lee $k_q$ y $x_q$ del espacio. Construye la cuadrícula en los modos canónico y al azar. Arma el ideal 3D completo con pesos $(1,1)$, $(2,1)$, $(3,2)$ y $(7,2)$. El control mira grado, cierre por divisores, pureza y serie exacta por incidencias.

Hubo 52 espacios, 13 por cada $n \in \{2, 4, 6, 8\}$, con $4 \le m \le 10$. Veinticinco tienen rectas puras. Hubo pares de los cuatro tipos. Seis espacios tienen $p = 1$ con un par G. Once sueltan un colgante en la quita.

- Pasaron 104 cuadrículas y 416 ideales, con 2.290.626 monomios.
- No hubo fallas. Todo ideal unitario pedido existió.
- El control negativo pasa a cero una celda no nula, una por espacio.
- El control 3D rechazó las 52 cuadrículas alteradas.

### 4.7 Lecturas sin objeciones

- Las parejas y la identidad $2E_i = 3X_i + D_i$.
- El lema de desperdicio en los cuatro tipos.
- Los rangos de M1 y M2.
- Cada transición del Paso 5 y el caso del colgante.
- La cuenta del Paso 6.
- La quita del Paso 7, salvo O4.
- La prueba del corolario, salvo O1.
- La frase "La prueba del Teorema P usa solo las condiciones por punto de $Q$".

## 5. Límites de la revisión

- Los recorridos cubren $n \le 10$ par y $m \le 16$. El modo de todas las parejas llega a $m \le 14$ con $n = 10$.
- El control con z3 cubre un rango menor (§4.2).
- El verificador mira las reglas locales con el criterio del cono. El control 3D completo usó una muestra: 52 espacios con $n \le 8$ y $m \le 10$.
- El corolario depende del Teorema S. La revisión anterior lo verificó.
- El modelo de DS′ es la lectura de la revisora de la §2 de SEGMENTOS.md.
- La revisora construyó $G_Q^0$ y $G_T^0$ con z3.
- El cómputo total fue de unos 40 minutos de CPU.

## 6. Reproducción

Los programas usan Python 3 y z3. Ejecutá desde [revision_segmentos/teorema_p/](revision_segmentos/teorema_p/):

```
zsh final_checks.sh
```

El guion corre todos los controles en serie, en unos 40 minutos. Cada programa tiene su propio tope de tiempo con `signal.alarm`. Los programas importan `../lib_seg.py` y `../../revision_cuadrados/lib.py`.

| Programa | Control | Registro |
|---|---|---|
| `construccion.py` | Biblioteca: Pasos 1 a 7 y verificación; ejemplos | `construccion.log` |
| `recorrido.py` | Recorridos en tres modos (§4.1, §4.3) | `recorrido_*.log`, `recorrido_*_fallas.jsonl` |
| `fijas_z3.py` | Cruce con el modelo z3, incógnitas fijas | `fijas_z3.log` |
| `cruce_z3.py` | Vectores por $q$ resueltos por z3 (§4.2) | `cruce_z3_p*.log`, `cruce_z3_p*.jsonl` |
| `controles.py` | Controles negativos (§4.4) | `controles.log` |
| `extras.py` | Hipótesis (O8, §4.5) | `extras.log` |
| `ideales_p.py` | Ideales 3D del corolario (§4.6) | `ideales_p.log` |
| `final_checks.sh` | Corre todo en serie | — |
