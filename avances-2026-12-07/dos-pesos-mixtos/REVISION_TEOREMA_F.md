# Revisión de CONO.md, §3.5: la franja y los movimientos universales

12 de diciembre de 2026. Instancia revisora independiente. Ningún humano revisó este texto.

Revisé el informe del autor sobre la franja. Ese informe no está publicado.
[CONO.md](CONO.md), §3.5, lo resume. La última sección controla ese resumen.
No conocí al autor ni su razonamiento. Busqué errores.
Las citas "§0" a "§6" remiten al informe del autor.
El informe llama (R1) a (R5) a las propiedades de bloque. La §3.5 las llama (P1) a (P5).
Mis programas y registros están en [revision_teorema_f/](revision_teorema_f/).
Etiquetas: **probado** (revisé la prueba), **comprobado** (cómputo propio), **falso**.

## 0. Dictamen

- El Lema C es correcto. Lo revisé caso por caso.
- La Proposición O es correcta como está enunciada.
- El Corolario es correcto.
- La §4.4 coincide con mi cómputo para $3 \le m \le 7$.
- El juicio de §0 y §6 no sale de la Proposición O. Es la observación E1.
- La Proposición O habla de una inducción con blanco en la región.
- No habla de la conjetura. No habla de los movimientos con otro blanco.
- Hallé un error de alcance (E1), un hueco (E2) y cinco detalles (E3 a E7).
- Con blanco "tiene cuadrícula", los movimientos cubren parte de T1 y casi todo T2.

## 1. Lema C

### 1.1 Reglas

- **Probado.** Las reglas (R1) a (R5) de §4.2 son las de un bloque genérico.
- Leí `segmentos/bloques.py`: `filas_validas`, `pura_celda`, `fila_pura` y `Familia`.
- Leí `mezcla.py` (`HOR`, `VER`, `resta`) e `induccion.dominio`.
- Con $n$ = GEN ninguna altura es cero. El dominio excluye solo la fila de abajo.
- `VER` equivale a la regla (R4): la celda de abajo tiene al menos tantas $w$.
- `HOR` prohíbe tres pares: $(w+a, 0)$, $(2w, 0)$ y $(2w, a)$.
- La pureza del $2w$ ya excluye los dos últimos. Queda (R5).
- Una $w$ de la última columna es pura solo abajo, por (R3′). Es (R2).
- **Comprobado.** Las reglas del informe y las mías dan los mismos bloques.
- Fuerza bruta sobre $5^{km}$ cuadrículas, con $km \le 10$: 0 diferencias (`reglas_informe.log`).

### 1.2 Pruebas

- **Probado (i).** Los dos casos, con $w$ abajo y sin ella, están completos.
- **Probado (ii).** Los cinco valores de $c_1$ están tratados.
- El emparejamiento es inyectivo: cada fila $(a, a)$ tiene su propia fila $(0, 0)$ debajo.
- Una fila $(0, 0)$ no es una fila $(a, a)$. Los pares no se pisan.
- **Probado (iii).** Los tres tipos con $w$ están tratados.
- El caso $w + a$ con $w$ abajo usa bien (R3), (R4) y (R5).
- Los tramos no se pisan. Cada tramo termina en $0$ o $a$.
- El máximo por fila es $r_k = (0, 2, 3, 4)$. Lo conté a mano.
- La cuenta de las filas $m - 2$ y $m - 1$ da $4k - 2$.
- No hallé casos faltantes. Hay dos descuidos de redacción (E5).

### 1.3 Búsqueda propia

- `bloques_rev.py` enumera los bloques desde las reglas. No importa `bloques.py`.
- Usa una programación dinámica por filas. Guarda todos los conteos.
- **Comprobado.** La fuerza bruta da los mismos conteos en diez pares $(k, m)$.
- **Comprobado.** Mis conteos son los de `bloques.Familia`, con $2 \le m \le 8$ y $k \le 4$.
- Son 28 pares $(m, k)$ iguales (`compara_bloques.log`).

Máximos propios (`bloques_rev.log`):

| $m$ | $L1_1$ | $L1_2$ | $L2_1$ | $L2_2$ | $L2_3$ | $L2_4$ |
|---|---|---|---|---|---|---|
| 2 | 2 | 6 | 2 | 6 | 10 | 14 |
| 3 | 4 | 8 | 2 | 8 | 12 | 18 |
| 4 | 4 | 10 | 2 | 10 | 14 | 22 |
| 5 | 6 | 12 | 2 | 12 | 17 | 26 |
| 6 | 6 | 14 | 2 | 14 | 20 | 30 |
| 7 | 8 | 16 | 2 | 16 | 23 | 34 |
| 8 | 8 | 18 | 2 | 18 | 26 | 38 |

- **Comprobado.** Cada máximo cumple la cota del Lema C.
- **Comprobado.** Valen $L1_1 = m + (m \bmod 2)$, $L1_2 = 2m + 2$, $L2_2 = 2m + 2$ y $L2_4 = 4m + 6$.
- **Comprobado.** Vale $L2_3 = 3m + 2$ con $m \ge 4$. La cota (iii) da $3m + 4$.
- Los valores coinciden con `cono/carga_bloques.log`.

## 2. Proposición O

### 2.1 Movimientos

- **Probado.** La prueba trata los cinco movimientos de `cono/teorema_f.py`. No falta ninguno.
- `eje1_no_llena` es un diagnóstico. No entra en el residuo.
- Los rangos de la prueba son los de `corre` y `cubierto_lento`:
  - movimientos 2 y 5: $2 \le h \le m - 2$ (`range(2, m - 1)`);
  - movimiento 3: $n - k \ge 2m + 1$;
  - movimiento 4: $n - k \ge 2m - 1$ y $m - 1 \ge 2$;
  - movimiento 5: $n - k \ge 2(m - h) + 1$;
  - anchos: $1 \le k \le 4$.
- Todo blanco pasa por `rnox` o por `en_region`. Entonces cumple la cota (e).
- **Probado.** Cada movimiento pide la cota de carga que dice la prueba:
  - movimiento 1: $s \ge n$;
  - movimiento 2: $s + 2t \ge nh$, con $t \le V$;
  - movimiento 3: carga del contenido $\ge km - s$;
  - movimiento 4: carga del contenido $\ge (n - k) + km - s$;
  - movimiento 5: carga del contenido más $2t$ $\ge h(n - k) + km - s$.
- **Probado.** La carga del contenido es $\#2w + 2\#w + 2\#a$.
- **Probado.** Vale carga $\le L2_k + 2V$, porque $V' \ge 0$. $\Delta V$ puede ser negativo.
- El bloque de los movimientos 4 y 5 tiene alto $m$. El Lema C se usa con $m$.

### 2.2 Umbrales rehechos

Caso $n = 2m + 1$:

- Movimiento 4, $k = 1$: $3m - s \le m + 1$. Da $s \ge 2m - 1$.
- Movimiento 4, $k = 2$: $4m - 1 - s \le 2m + 2$. Da $s \ge 2m - 3$.
- Movimiento 5, $h = 2$: $5m - 2$, $4m - 4$, $4m - 8$ y $4m - 12$.

Caso $n = 2m + 2$:

- Movimiento 3, $k = 1$: $2V + s \ge m - 2$.
- Movimiento 4: $3m - 1$, $2m - 2$ y $2m - 5$.
- Movimiento 5, $h = 2$: $5m$, $4m - 2$, $4m - 6$ y $4m - 10$.
- El mínimo es $m - 2$ para $m \ge 3$.

- **Probado.** Los umbrales del informe son correctos.
- **Comprobado.** `umbrales_rev.py` los recalcula para $3 \le m \le 40$: 0 desacuerdos.
- **Comprobado.** Con las cotas del Lema C, ninguna celda de T1 o T2 pasa. $3 \le m \le 40$.
- **Comprobado.** Las celdas vecinas a T1 y T2 pasan una condición. Las fórmulas son justas.

### 2.3 Residuo propio

- `region_rev.py` escribe la región, $h_3^{\max}$ y X desde INDUCCION.md.
- `residuo_rev.py` aplica los movimientos con mis contenidos. No importa `cono/teorema_f.py`.
- **Comprobado.** Las 15 filas de la tabla de §2 con $3 \le m \le 7$ salen iguales.
- Coinciden $R_m(n)$, X, franja, las cinco bajas, el residuo y el núcleo.
- **Comprobado.** T1 y T2 quedan dentro del residuo, con $3 \le m \le 7$.

### 2.4 Sección 4.4

- **Comprobado.** O = celdas llenas del residuo, con $3 \le m \le 7$ y las tres $n$.
- **Comprobado.** O = T1 y O = T2, con $4 \le m \le 7$. O es vacío en $n = 2m + 3$.
- **Comprobado.** Con $m = 3$ y $n = 7$, O tiene 34 vectores.
- No revisé $8 \le m \le 10$ con código propio.

## 3. Corolario

- **Probado.** $H$ es entero. $v_m$ cumple (a), (b), (c), (d) y (e).
- **Probado.** Cumple (f). La sucesión $c = (1, 1, 0, \dots, 0)$ sirve, con $v_t = 0$.
- Cada sumando vale $\ge \lfloor (2m - 1)/3 \rfloor \ge 1$. Entonces $h_3^{\max} \ge m \ge 1$.
- **Probado.** No está en X: $s \ge 1$. Está en T1 con $m \ge 4$.
- **Comprobado.** `corolario_rev.py`, con $4 \le m \le 30$: en la región, fuera de X, en T1.
- Mi $h_3^{\max}(2m + 1, m, 1, 0)$ va de 10 a 599. Siempre es $\ge 1$.
- **Comprobado.** `induccion.en_region` y `lema6` dan lo mismo, con $4 \le m \le 30$.
- **Comprobado.** Ningún movimiento cubre $v_m$, con $4 \le m \le 8$. Control directo.

## 4. Alcance

### 4.1 Qué prueba la proposición

- Prueba esto: ningún movimiento 1 a 5 lleva $v$ a un $v'$ de la región.
- La única razón es la cota (e) de $v'$.
- Entonces falla una inducción precisa: la que pide $v' \in R \setminus X$.
- No dice nada de la conjetura de Stanley.
- No dice nada del enunciado del Teorema F. El informe lo aclara en §6.
- No dice si los vectores de T1 vienen de una configuración.
- No dice si $v'$ tiene cuadrícula. Ese es el punto de E1.

### 4.2 El ancho 4

- La forma de T1 depende del ancho. El umbral $4m - 12$ sale de $k = 4$ y $h = 2$.
- El movimiento 5 admite $k \le 2h$ con $n = 2m + 1$. Con $h = 2$ es $k \le 4$.
- Los movimientos 3 y 4 ya tienen $k \le 3$ por el rango de $n$. El tope no los toca.
- Sin tope de ancho, la misma prueba da una familia menor. Es E2.
- T2 y el testigo $v_m$ no dependen del tope.

## 5. Observaciones

### E1. El juicio no sale de la Proposición O (error de alcance, §0 y §6)

- §6 dice: "Con los movimientos 1 a 5, el Teorema F no es viable. Lo prueba la Proposición O."
- §6 dice: "Hace falta un movimiento que quite una fila de carga cercana a n."
- **Falso** en esa lectura. La obstrucción viene del blanco, no de los movimientos.
- La cota (e) no es una regla de la cuadrícula. CONO.md, §2.7, ya lo dice.
- El Lema B1 pide solo que $v'$ tenga cuadrícula relajada.
- **Comprobado.** Hay $v'$ fuera de la región con cuadrícula relajada.
- Ejemplo: $v' = (9, 3, 1, 1, 13, 0)$. Su carga es $33 > 27$.
- `induccion.controla` aprueba su cuadrícula (`alcance_ejemplo.log`).
- El movimiento 1 da de ahí una cuadrícula para $(9, 4, 1, 1, 13, 0)$. Está en T1(4).
- El testigo $v_4 = (9, 4, 1, 1, 14, 0)$ sale por el movimiento 4.
- Su $v'$ es $(7, 3, 1, 1, 9, 0)$, con carga $25 > 21$. El bloque tiene ancho 2.
- `induccion.controla` aprueba las dos cuadrículas.
- **Comprobado.** Cambié el blanco por "tiene cuadrícula relajada" (`alcance_rev.py`).
- Uso la programación dinámica exacta `induccion.dp_capas`.

| $m$ | $n$ | residuo | cubiertos | quedan | T | T cubiertos |
|---|---|---|---|---|---|---|
| 4 | 9 | 229 | 114 | 115 | 115 | 43 |
| 4 | 10 | 53 | 52 | 1 | 46 | 45 |
| 5 | 11 | 1237 | 803 | 434 | 853 | 474 |
| 5 | 12 | 268 | 255 | 13 | 231 | 223 |
| 6 | 13 | 4208 | 2891 | 1317 | 3504 | 2269 |
| 6 | 14 | 793 | 777 | 16 | 725 | 709 |

- T1 pierde del 37 al 65 % de sus vectores. T2 pierde del 96 al 98 %.
- $v_5 = (11, 5, 1, 1, 23, 0)$ también queda cubierto, por el movimiento 4.
- $v_6 = (13, 6, 1, 1, 35, 0)$ no queda cubierto (`alcance_testigo.log`).
- Entonces T1 ∪ T2 no es una obstrucción de los movimientos. Es una obstrucción del blanco.
- Con el blanco mayor queda un residuo menor: 116, 447 y 1333 vectores ($m = 4, 5, 6$).
- Ese residuo también crece. La Proposición O no lo describe ni lo prueba.
- El juicio "los movimientos 1 a 5 no alcanzan" puede ser cierto. Hoy no está probado.
- Arreglo 1: reescribí el juicio. Decí "la inducción con blanco en $R \setminus X$ no cierra".
- Arreglo 2: borrá "el obstáculo es la carga" y "lo prueba la Proposición O" de §6.
- Arreglo 3: medí el residuo con el blanco "tiene cuadrícula relajada".
- Arreglo 4: buscá la obstrucción de ese residuo. Debe salir de las reglas, no de (e).
- Límite de mi cómputo: solo $4 \le m \le 6$, con la clase relajada única.
- Una inducción real sobre esa clase pide además su propia base. No la revisé.

### E2. La forma de T1 depende del ancho 4 (hueco)

- La Proposición O fija $k \le 4$ por la definición de los movimientos.
- Dos bloques seguidos forman un bloque genérico más ancho. El Lema B1 lo admite.
- Entonces el tope $k \le 4$ es una elección del programa.
- La prueba de (iii) vale para todo $k$: cada tramo suma a lo sumo su largo.
- Da $r_k \le k$ y $L2_k \le km + 2k - 2$, con $k \ge 2$. Es un bosquejo mío.
- **Comprobado.** Vale con $k = 5$, $m \le 8$ y con $k = 6$, $m \le 7$.
- Con $k = 6$ la cota es justa: $L2_6 = 6m + 10$ (`ancho6.log`).
- Sin tope, el umbral del movimiento 5 es $h(2m + 1 - k) - 2k + 2$, con $k \le 2h$.
- Su mínimo es $m$, en $h = m - 2$ y $k = 2m - 4$.
- **Comprobado** (`umbrales_rev.py`, $4 \le m \le 40$). Sin tope de ancho queda:
  - en $n = 2m + 1$: $s \le 2m - 4$ y $2V + s \le m - 1$;
  - en $n = 2m + 2$: $2V + s \le m - 3$. T2 no cambia.
- $v_m$ sigue adentro: $s \le 2 \le m - 1$.
- Arreglo: agregá esta nota a §4.3. Decí que T1 vale para ancho $\le 4$.
- El Corolario y T2 valen para todo ancho. Falta escribir la prueba general de (iii).

### E3. Definiciones fuera del informe (detalle)

- §1 dice "como en el pedido" para X, franja, cubierto y los movimientos.
- El lector no tiene el pedido.
- Arreglo: copiá a §1 las definiciones del docstring de `cono/teorema_f.py`.

### E4. Nombres de las reglas (detalle)

- (R1) a (R5) de §4.2 no son (R1) a (R5) de MEZCLA.md, §1.
- En MEZCLA, (R1) es la monotonía horizontal y (R5) es la fila de abajo.
- Arreglo: llamá (B1) a (B5) a las reglas de bloque.
- Agregá una línea que las derive de `HOR`, `VER` y `pura_celda`.

### E5. Redacción de la prueba de (iii) (detalle)

- El tramo "[w, 0 o a]" debe ser "[w, 0]". Una $w$ fuera de la fila de abajo pide $0$.
- La prueba no dice por qué el tramo $[2w, w, 0]$ cabe.
- Cabe por (R2): un $2w$ fuera de la fila de abajo está en una columna $\le k - 3$.
- La prueba no dice que $w + a$ no va en la última columna. También es (R2).
- Ninguno de los tres cambia la cota.
- Arreglo: corregí el tramo y agregá las dos frases.

### E6. Corolario: (f) y T2 (detalle)

- La prueba de (f) dice "con $c_t \le 2$" y concluye $h_3^{\max} \ge 1$.
- No muestra una sucesión admisible. $h_3^{\max}$ debe estar definido.
- Arreglo: escribí $c = (1, 1, 0, \dots, 0)$ y $v_t = 0$. Da $h_3^{\max} \ge m$.
- El informe no prueba que T2(m) tenga vectores para todo $m$.
- Testigo propuesto: $u_m = (2m + 2, m, 2, 1, m(m + 1) - 5, 0)$, con $s = 0$.
- No está en X: $H_3 = 2 \le m \cdot o(n)$, porque $o(2m + 2) \ge 2$.
- **Comprobado.** $u_m$ está en la región, fuera de X y en T2, con $3 \le m \le 30$.
- **Comprobado.** Ningún movimiento cubre $u_m$, con $3 \le m \le 8$ (`t2_testigo.py`).

### E7. Textos viejos en los programas (detalle)

- `carga_bloques.py` decía "Lema B" y "cota probada B_k". El informe dice Lema C.
- Las cotas B_k del programa no son las del Lema C.
- Arreglo: actualizá el docstring o borrá la columna B.

## 6. Resumen por etiqueta

Probado (revisé la prueba y no hallé errores):

- Lema C, (i), (ii) y (iii).
- Proposición O, con blanco en $R \setminus X$ y ancho $\le 4$.
- Corolario: $v_m \in$ T1(m) para $m \ge 4$.

Comprobado (cómputo propio):

- Conteos de bloques iguales a `bloques.py`, con $m \le 8$ y $k \le 4$.
- Máximos del Lema C, con $m \le 8$.
- Umbrales de la Proposición O, con $3 \le m \le 40$.
- Tabla de §2 y §4.4, con $3 \le m \le 7$.
- $v_m$ en la región y fuera de X, con $4 \le m \le 30$.
- Vectores de T1 y T2 cubiertos desde un $v'$ con cuadrícula, con $4 \le m \le 6$.

Falso:

- "La Proposición O prueba que los movimientos 1 a 5 no alcanzan" (§6). Ver E1.
- "El obstáculo es la carga" (§6). Los movimientos dan cuadrícula a $v_4$ y $v_5$ (E1).

## 7. Comandos

Corré desde `revision_teorema_f/`:

```
python3 bloques_rev.py 8 5 > bloques_rev.log
python3 compara_bloques.py 8 > compara_bloques.log
python3 ancho6.py > ancho6.log
python3 reglas_informe.py > reglas_informe.log
python3 umbrales_rev.py 40 > umbrales_rev.log
python3 residuo_rev.py 3 4 5 > residuo_rev_m3_5.log
python3 residuo_rev.py 6 7 > residuo_rev_m6_7.log
python3 corolario_rev.py 30 > corolario_rev.log
python3 t2_testigo.py 30 > t2_testigo.log
python3 alcance_ejemplo.py > alcance_ejemplo.log
python3 alcance_rev.py 4 > alcance_rev_m4.log
python3 alcance_rev.py 5 > alcance_rev_m5.log
python3 alcance_rev.py 6 > alcance_rev_m6.log
python3 alcance_testigo.py 4 5 6 > alcance_testigo.log
```

- `bloques_rev.py` va primero: escribe `contenidos_rev.json`.
- Cada proceso usó menos de 6 minutos y menos de 0.3 GB.
- `bloques_rev.py`, `region_rev.py`, `residuo_rev.py` y `umbrales_rev.py` no importan nada del repositorio.
- `compara_bloques.py`, `corolario_rev.py` y los `alcance_*` importan `../segmentos`. Solo leen.
- Los registros de esta carpeta salen de estos comandos.

## 8. Control de la §3.5

Controlé el borrador de la §3.5 de CONO.md, de 172 líneas.
Los primeros doce dígitos de su SHA-256 son `9ea1363f1566`.
El borrador va antes de "## 4. Línea C". No lo apliqué.

### 8.1 Dictamen

- La §3.5 es correcta. No hallé errores de prueba ni cifras falsas.
- Resuelve las observaciones E1 a E7.
- Hallé seis detalles nuevos, E8 a E13. Ninguno cambia un resultado.

### 8.2 Observaciones E1 a E7

| Observación | Estado | Dónde |
|---|---|---|
| E1, alcance | resuelta | título, "Qué prueba y qué no", "Qué falta" |
| E2, ancho 4 | resuelta | "Qué prueba y qué no", último punto |
| E3, definiciones | resuelta, salvo E8 | cubierto y movimientos 1 a 5 |
| E4, nombres | resuelta | (P1) a (P5) |
| E5, prueba de (iii) | resuelta | tramo $[w, 0]$ y las dos frases de (P2) |
| E6, (f) y $T_2$ | resuelta | sucesión $c$ y testigo $u_m$ |
| E7, textos viejos | resuelta | `cono/carga_bloques.py` dice "Lema C" |

- E1: la §3.5 ya no dice que el obstáculo es la carga.
- Dice que falla solo la inducción con blanco $R \setminus X$. Es lo correcto.
- E2: la §3.5 marca la cota $L' \le km + 2k - 2$ como comprobada, sin prueba. Es lo correcto.

### 8.3 Afirmaciones nuevas

- **Probado.** El Teorema F vale con $m \le 12$. Sale de la prueba del Teorema 4.
- Los vectores de $E \cup P$ cumplen $n \le 2m$ o están en $X$.
- **Probado.** Lema C: la versión de la §3.5 conserva los casos del informe.
- **Probado.** Proposición O: rehíce cada umbral del texto. Son los de mi §2.2.
- **Probado.** $u_m$ está en $T_2(m)$ para $m \ge 3$. Controlé cada paso:
  - carga: $6 + 4 + 2m(m + 1) - 10 = 2m^2 + 2m = nm$. Así $s = 0$;
  - (a): $H = m(m + 1) - 5 \ge 7$;
  - (b) y (c): $C + V = 1$ y $2C + V = 2$;
  - (d): $m(m + 1) + 2 \le (m + 1)(2m + 1)$;
  - (f): $c = (1, 1, 0, \dots, 0)$ da $h_3^{\max} \ge m \ge 2$;
  - fuera de $X$: $n \ge 8$ es par, así $o(n) \ge 2$ y $H_3 = 2 \le 2m$;
  - $T_2$: $2V + s = 0 \le m - 3$.
- **Comprobado.** `t2_testigo.py` lo confirma con $3 \le m \le 30$.
- **Probado.** $v_m$: los pasos de la §3.5 son los de mi §3.
- **Comprobado.** El ejemplo de $v_4$ es exacto (`alcance_ejemplo.log`).
  - El bloque tiene ancho 2 y conteo $(0, 0, 0, 5)$. Su contenido es $(0, 0, 5, 0)$.
  - $v' = (7, 3, 1, 1, 9, 0)$ carga $3 + 4 + 18 = 25 > 21$.
  - `induccion.controla` aprueba la cuadrícula de $v'$ y la de $v_4$.
- **Comprobado.** Los porcentajes salen de mi tabla de E1: 37, 56 y 65 % en $T_1$.
- En $T_2$ son 97,8, 96,5 y 97,8 %. El texto dice "del 96 al 98 %": vale.
- **Comprobado.** El residuo menor es 116, 447 y 1333. Contiene a $v_6$ (`alcance_testigo.log`).
- **Comprobado.** Las filas $3 \le m \le 7$ de la tabla coinciden con mi cómputo.
- Las columnas franja, residuo y $T_1 \cup T_2$ suman bien las tres $n$.
- No rehíce las filas $8 \le m \le 10$ ni la columna "tras eje1".
- **Comprobado.** Sin tope de ancho queda $2V + s \le m - 1$ (`umbrales_rev.log`).
- El estilo pasa: `estilo.py` da 0 frases largas.

### 8.4 Errores nuevos

**E8 (detalle). Movimientos 4 y 5 incompletos.**

- El movimiento 5 no da la cota de $t$ ni el rango de $h$.
- Los movimientos 4 y 5 no dicen el alto del bloque.
- En `cono/teorema_f.py` vale $t \le (n - k)\lfloor h/2 \rfloor$ y $2 \le h \le m - 2$. El bloque tiene alto $m$.
- La prueba no cambia: usa solo $V' \ge 0$ y el Lema C con alto $m$.
- Arreglo: agregá esas tres condiciones a la lista.

**E9 (detalle). "La fila de abajo" en la prueba de (ii).**

- "Emparejá cada fila $(a, a)$ con la fila de abajo" es ambiguo.
- En (P1), "la fila de abajo" es la fila $m - 1$. Aquí es la fila siguiente.
- La frase final omite los dos casos del informe.
- Arreglo: escribí "con la fila que tiene debajo". Agregá los dos casos:
  - si la fila $m - 1$ queda en un par, la carga es $\le 2m$;
  - si no, la carga es $\le 2(m - 1) + 4$.

**E10 (detalle). Nombres que chocan.**

- "Lema C" choca con los Lemas C1 a C3 de la §4.
- La §3 numera B1 a B4. La §3.5 rompe esa serie.
- "Teorema F" nombra un enunciado abierto.
- Arreglo: usá Lema B5, Proposición B6 y Corolario B7. Usá "Conjetura F".
- Si cambian los nombres, cambiá también los docstrings de `cono/`.

**E11 (detalle). Origen de (P1) a (P5).**

- El texto dice que salen de `HOR`, `VER` y `pura_celda` de bloques.py.
- `HOR` y `VER` están en mezcla.py. (P1) sale de `induccion.dominio`.
- (P2) sale de `filas_validas` y de `pura_celda`.
- Arreglo: citá los cuatro orígenes.

**E12 (detalle). "Lo da la base del Teorema 4".**

- La base cubre $n \le 2m + 3$. El paso cubre $n \ge 2m + 4$.
- Arreglo: escribí "lo da la prueba del Teorema 4".

**E13 (detalle). Pasos sin razón en el Corolario.**

- La cota (d) de $v_m$ va sin razón. La razón es $H < m(2m + 1)/2$.
- Falta (a) en los dos testigos: $H \ge 0$.
- "Así cubren del 37 al 65 %" no tiene sujeto. El sujeto es "los movimientos".
- Arreglo: agregá las dos razones y el sujeto.
