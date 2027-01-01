# Revisión de la §3.6 de CONO.md: ningún marco cubre la franja

12 de diciembre de 2026. Claude Fable 5.2. Ningún humano revisó este texto.

Revisión independiente del borrador de la §3.6 y de [marcos/MARCOS.md](marcos/MARCOS.md).
Los programas y registros están en [revision_marcos/](revision_marcos/).
La revisión no leyó ni corrió los programas de `marcos/`.

## 0. Dictamen

- La Proposición B8 y el Corolario B9 son correctos. No hallé errores de prueba.
- Los dos hechos del movimiento 6 son correctos. El borrador no escribe su prueba.
- Toda cifra que controlé con cómputo propio coincide con MARCOS.md.
- Hallé un error de enunciado (R1) y seis arreglos menores (R2 a R7).

Cada punto lleva una marca:

- **probado**: seguí la prueba línea por línea;
- **comprobado**: lo dio un cómputo propio;
- **sin controlar**: no lo revisé.

## 1. Errores y arreglos

**R1. Falta $m' \ge 2$ en "tamaño cubierto" (error de enunciado).**

- El borrador define cubierto con $m' < m$ y $n' \ge 2m' + 1$. No pide $m' \ge 2$.
- La §3.5 y MARCOS.md piden $2 \le m'$. MARCOS.md usa $h \le m - 2$.
- Con $m' = 1$ permitido, la cifra 21 del caso $m = 3$ es falsa.
- **Comprobado.** Con $m' \ge 2$ el residuo tiene 21 vectores. Con $m' \ge 1$ tiene 20.
- El vector que sale es $(7, 3, 1, 1, 5, 2)$.
- Tiene un marco desde $(4, 1, 1, 0, 1, 0)$, con $h = 2$ y $k = 3$.
- `testigo_m1.py` arma esa cuadrícula. `verifica_grilla` la aprueba.
- Con $m = 4$ el residuo tiene 76 vectores en los dos casos.
- La Proposición B8 no cambia: su prueba vale con $1 \le h \le m - 1$.
- *Arreglo.* Escribí $2 \le m' < m$ en "Marcos" y en la Conjetura B10.
  Agregá una frase: la prueba de B8 (ii) vale también con $m' = 1$.

**R2. Falta $V \ge 0$ en la definición de $D_m$.**

- El borrador pide solo $s \ge 0$ y $s + 2V \le m - 4$.
- Con $V < 0$ el conjunto es infinito. El conteo y la cota (a) fallan.
- La prueba de (a) muestra $H > 0$. No muestra $V \ge 0$.
- *Arreglo.* Escribí "con $H$ y $V$ enteros, $V \ge 0$, $s \ge 0$ y $s + 2V \le m - 4$".

**R3. Dos hechos "probados" sin prueba escrita.**

- El borrador marca como probados el bloque $[w\ 0]$ y la pertenencia de $v'$. No da la prueba.
- Los dos hechos son ciertos (§4). *Arreglo.* Agregá estas líneas.
- Bloque: cada $w$ de arriba tiene un $0$ a la derecha. Las dos $w$ de abajo son puras por (R3′).
  La columna 1 lleva $0$ y una $w$ abajo: es de corte.
- $v'$: vale $H \ge m^2 - 1$. Así $H' = H - m - 1 \ge 0$.
- (b) y (c) no cambian. (d): $4 + H' \le (2m^2 - m - 1)/2 \le \binom{2m - 1}{2}$, pues $(2m - 3)(m - 1) \ge 0$.
- (f): la misma elección, con $2 + V \le 2m - 1$.
- La carga baja $2m + 2$ y $nm$ baja $2m$. Así $s' = s + 2 > 0$, y $v' \notin X$.

**R4. La cápsula convexa: el rango de $m$ es menor.**

- El borrador dice "con $m \ge 4$" bajo el título "comprobado, con $3 \le m \le 7$".
- MARCOS.md, §2.3, mide huecos solo con $m = 4$, 5 y 6. No mide $m = 7$.
- *Arreglo.* Escribí "con $m = 4$, 5 y 6". Limitá la conclusión a esos $m$.

**R5. La carga máxima es de $G$, y con $m = 7$ tiene topes.**

- El borrador dice "la carga máxima de una cuadrícula". MARCOS.md mide el máximo en $G$.
- Con $m = 7$, $G$ lleva los topes $\#a \le 21$ y $\#(w + a) \le 21$.
- Así la cifra con $m = 7$ es una cota inferior del máximo.
- *Arreglo.* Escribí "la carga máxima en $G$". Agregá: "con $m = 7$, dentro de (b)".

**R6. El residuo de 317 vectores depende de $k \le 10$.**

- Con $m = 7$ y $n = 16$ faltan los anchos 11 y 12 (MARCOS.md, §3.2).
- Así los 26 vectores de esa celda son una cota superior. El total 317 también.
- *Arreglo.* Escribí "con $k \le 10$ quedan a lo sumo 317 vectores".

**R7. Dos frases imprecisas, sin efecto en la prueba.**

- "Sobre las columnas de $v'$": una fila agregada después de un bloque también lo cubre.
  *Arreglo.* Escribí "sobre las columnas que ya existían".
- El contenido $(0, 0, 0, m + 1)$ sigue el orden de la §0. MARCOS.md escribe $(0, 0, m + 1, 0)$.
  Los dos dicen $\Delta H = m + 1$. *Arreglo.* Escribí "$\Delta H = m + 1$" en el borrador.

## 2. Proposición B8 (i): probado

- Carga $= 3 + 4 + 2H + 2V$. Vale $nm = (2m + 1)m \equiv m \pmod 2$. La paridad de $s$ es correcta.
- Con $m$ impar vale $r = 0$ y $u + V \le (m - 5)/2 = j - 1$.
- Con $m$ par vale $r = 1$ y $u + V \le (m - 6)/2 = j - 1$.
- Los pares $(u, V) \ge 0$ con $u + V \le j - 1$ son $j(j + 1)/2$. Cada par fija un $H$ entero.
- (a): $nm - s - 2V - 7 \ge 2m^2 - 3 > 0$. Pide $V \ge 0$ en la definición (R2).
- (b), (c) y (d): las tres cuentas son correctas. Vale $nm = \binom{2m + 1}{2}$.
- (f): $\sum c_t = 2C$, $\sum v_t = 2V$, $1 + V \le m - 1$ y $2 + V \le n$. Los otros sumandos son $\ge 0$.
- $X$: el Lema 8 de INDUCCION pide $H_3 > m \cdot o(n)$. Con $n \ge 11$ impar vale $o(n) \ge 1$.
- **Comprobado** (`familia.py`, $5 \le m \le 30$): fuerza bruta sobre $H$ y $V$.
  Da $|D_m| = j(j + 1)/2$. `induccion.en_region` acepta cada vector. Ninguno está en $X$.
- **Comprobado**: $D_3$ y $D_4$ son vacíos.

## 3. Proposición B8 (ii) y Corolario B9: probado

Controlé cada línea contra `HOR`, `VER` y `verifica_grilla` de mezcla.py.

- **Forma del marco.** Las filas van arriba y los bloques a la izquierda.
  Así $v'$ queda en la esquina de abajo a la derecha.
- Un bloque puesto antes que una fila tiene alto menor que $m$. Igual llega a la fila de abajo.
- Una fila agregada lleva $0$ y $a$ sobre todo lo que ya existía.
  Sus celdas $w$ caen en bloques puestos después. Vale en cualquier orden.
- El primer bloque queda pegado a $v'$. Su última columna es la columna $k - 1$.
- **$2w$.** `VER` admite bajo un $2w$ solo otro $2w$. Correcto.
- **Fila de abajo.** (R5) da $0$, $w$ o $2w$. (R4) y (R5) dan $0$ en la última celda.
  Quedan $2m$ celdas, y una es el $2w$. La cota $2m - 1$ es correcta.
- **Otras filas.** La altura de una $w$ es nula solo en $(n - 2, m - 1)$. (R3′) pide $i = m - 1$.
  $w - a$ no es una rebaja. Así cada $w$ pide un $0$ a la derecha.
  Hay $2m$ columnas útiles y no hay dos $w$ seguidas. La cota $m$ es correcta.
- **Columna de corte.** `bloques.filas_validas` admite $0$, $a$ o $w$ en la última columna.
  `pura_celda` con `der = None` rechaza una $w$ fuera de la fila de abajo. Correcto.
- **Filas agregadas.** Un bloque deja $k_i - 1$ lugares, sin dos $w$ seguidas.
  Da $\lceil (k_i - 1)/2 \rceil = \lfloor k_i/2 \rfloor$. La suma da a lo sumo $\lfloor k/2 \rfloor$.
- **Suma.** Rehice el álgebra: da $2m^2 + 2m + 1 + 2V - 2h(m - \lfloor k/2 \rfloor)$.
- $h(m - h)$ es cóncava. Su mínimo con $1 \le h \le m - 1$ es $m - 1$.
- La carga de $v$ es $\ge 2m^2 + 4 + 2V$. La contradicción es correcta, con margen 1.
- **Comprobado** (`familia.py`): la cota vale para todo $(h, k)$, con $5 \le m \le 30$.
- **Comprobado** (`marco_z3.py`, $m = 5, 6, 7$): control directo, sin pasar por $v'$.
  z3 busca una cuadrícula de $v \in D_m$ con las dos condiciones del marco.
  Responde `unsat` en los 24, 35 y 48 pares $(h, k)$ de cada vector. Sin condiciones responde `sat`.
- **Corolario B9.** La lógica es correcta. $D_m \subseteq R \setminus X \subseteq K$ está en la franja.
  (A) da cuadrícula a $v'$, pues $n' \ge 2m' + 1$. El Lema B1 da una cuadrícula de $v$. B8 lo niega.
- "La prueba no usa (e)": correcto. No usa ninguna cota de $v'$.

## 4. Movimiento 6

- **Probado.** El bloque $[w\ 0]$ es genérico, con $\Delta H = m + 1$. Ver R3.
- **Probado.** $v' \in R_m(2m - 1) \setminus X$ con holgura $s + 2$. Ver R3.
- **Comprobado** (`residuo.py`): el conteo $(0, 0, 0, m + 1)$ está entre los bloques de ancho 2.
- **Comprobado** (`familia.py`, $5 \le m \le 30$): `en_region` acepta $v'$, y su holgura es $s + 2$.

## 5. Cómputo propio

Todas las cuadrículas pasan `mezcla.verifica_grilla` y el conteo, sin z3.

| punto | resultado | marca |
|---|---|---|
| (a) $D_5$, $D_6$ y $D_7$ tienen cuadrícula relajada | 5 vectores, `sat` | comprobado |
| (b) el $v'$ del movimiento 6 tiene cuadrícula | 5 vectores, `sat` | comprobado |
| (b) $[w\ 0]$ más la cuadrícula de $v'$ da una de $v$ | 5 vectores | comprobado |
| (c) $(15, 7, 34, 1, 3, 0)$ tiene cuadrícula | `sat`; (d): 106 contra 105 | comprobado |
| (d) residuo con blanco $G^*$, $m = 3$, $n = 7$ | 21 con $m' \ge 2$; 20 con $m' \ge 1$ | comprobado, ver R1 |
| (d) residuo con blanco $G^*$, $m = 4$, $n = 9$ | 76 | comprobado |
| (d) ejemplos $(7, 3, 1, 1, 7, 0)$ y $(9, 4, 2, 1, 13, 0)$ | están en el residuo | comprobado |
| (d) carga máxima en $G$ menos $nm$, $m = 3$ | 5, 6, 7 | comprobado |
| (d) carga máxima en $G$ menos $nm$, $m = 4$ | 8, 9, 10 | comprobado |

`residuo.py` usa una programación dinámica propia por columnas, exacta y sin topes.
Da además estas cifras de MARCOS.md, con $m = 3$ y $m = 4$. Todas coinciden.

- Tabla de §2.2: $|G|$, $|R|$, $|X|$ y las violaciones de (b) a (f), en las seis celdas.
- $\beta_{\max} = 3, 4, 5$ con $m = 3$ y con $m = 4$. $K(3)$ tiene cuadrícula; $K(4)$ no.
- Ejemplo $(9, 4, 10, 1, 3, 0)$: es el único de $K(4)$ sin cuadrícula con $n = 9$.
- Residuo con blanco $R \setminus X$ y marcos: 45, 10, 3 y 229, 53, 7.
- Holgura máxima del residuo con blanco $G^*$: 3 y 5.
- Movimientos 1 a 6 con blanco $G^*$: residuo vacío en las seis celdas.
- Movimientos 1 a 6 con blanco $R \setminus X$: 2, 0, 0 y 11, 3, 0.

## 6. Cifras del borrador contra MARCOS.md

| cifra del borrador | MARCOS.md | marca |
|---|---|---|
| $\lvert D_m \rvert = j(j + 1)/2$ | §4.1 | probado |
| 21 y 76 vectores sin marco | §4.2 | comprobado, ver R1 |
| carga máxima $nm + n - 1$ o $nm + n - 2$ | §2.2, columna final | comprobado con $m \le 4$ |
| $K(3)$ sí, $\beta = 4$ no | §2.3 | comprobado con $m \le 4$ |
| (c) vale; (d) falla en $(15, 7, 34, 1, 3, 0)$ | §2.2 | (d) comprobado; (c) con $m \le 4$ |
| huecos de la cápsula con $m \ge 4$ | §2.3: solo $m = 4, 5, 6$ | sin controlar, ver R4 |
| contenido $(0, 0, 0, m + 1)$ | §5.1, en otro orden | probado, ver R7 |
| residuo vacío con movimientos 1 a 6 | §5.1 | comprobado con $m \le 4$ |
| 317 vectores | §5.1: $2 + 14 + 38 + 64 + 199$ | suma correcta; ver R6 |
| 197, 60, 59 y 1 | §5.1; suman 317 | sin controlar |

Diferencia sin efecto: el borrador usa $h \le m - 1$ y MARCOS.md usa $h \le m - 2$ (R1).

## 7. Sin controlar

- Los residuos con $m = 5$, 6 y 7: 276, 892 y 2436, y la tabla de §3.3.
- $K(3)$, la carga máxima y la regla (c) con $m \ge 5$.
- Los huecos y las facetas de la cápsula convexa.
- El reparto de los 317 vectores por condición violada.
- Los topes de $m = 7$ y la equivalencia con los marcos generalizados.
- La Conjetura B10 con $m \ge 5$.

## 8. Estilo

- `estilo.py` da 0 frases de más de 15 palabras en el borrador.
- El borrador no tiene rutas locales.

## 9. Reproducción

Corré desde `revision_marcos/`. Cada proceso tardó menos de un minuto. No medí la memoria.

```
nice -n 10 python3 -B familia.py 30            # familia.log
nice -n 10 python3 -B cuadriculas.py 5 6       # cuadriculas_m5_m6.log
nice -n 10 python3 -B cuadriculas.py 7         # cuadriculas_m7.log
nice -n 10 python3 -B cuadriculas.py d         # cuadricula_d.log
nice -n 10 python3 -B marco_z3.py 5 6 7        # marco_z3.log
nice -n 10 python3 -B residuo.py 3             # residuo_m3.log
nice -n 10 python3 -B residuo.py 4             # residuo_m4.log
nice -n 10 python3 -B testigo_m1.py            # testigo_m1.log
```
