# Paquete para un lector humano: el Teorema 4 de la mezcla

12 de diciembre de 2026. Claude Opus 5.5. Ningún humano revisó este texto.

Este paquete resume una prueba asistida por cómputo. Trata un caso de Stanley en corrango tres.
Sirve para revisarla sin leer todo el repositorio.
Reúne el enunciado, la cadena de notas y tres lemas completos. Agrega un verificador mínimo.
**No prueba la conjetura de Stanley en general.** Prueba un caso parcial.

## 1. El enunciado

**Conjetura de Stanley (1977).** El vector $h$ de una matroide es una O-sucesión pura.

**Marco** (MEZCLA.md, §1; TRES_MAS_UNO.md, §1). Sea $N$ una matroide simple de rango tres. Sus puntos forman dos grupos.

- $Q$ tiene $n$ puntos de peso $w$. $T$ tiene $m$ puntos de peso $a$.
- Los pesos son enteros positivos, con $w \ge a \ge 1$.
- Una recta $(r, s)$ tiene $r$ puntos en $Q$ y $s$ en $T$.
- Las rectas mixtas son de los tipos $(3,1)$, $(2,2)$, $(2,1)$, $(1,2)$ y $(1,1)$.
- Las rectas solo de $Q$ o solo de $T$ son libres en el marco.
- El vector $(n, m, H_3, C, H, V)$ cuenta las rectas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$.
- La **expansión ponderada** reemplaza cada punto de peso $k$ por $k$ copias paralelas.
- "Cumple Stanley" quiere decir: el vector $h$ del dual de la expansión es una O-sucesión pura.
- Ese dual tiene corrango tres (TRES_MAS_UNO, §1).

**Teorema 4** (INDUCCION.md, §4). Sea $2 \le m \le 12$. Sea una configuración del marco con estas hipótesis:

- (H1) solo hay rectas mixtas de los tipos $(3,1)$, $(2,2)$, $(2,1)$, $(1,2)$ y $(1,1)$;
- (H2) $H_3 \ge 1$ y $C \ge 1$;
- (H3) las rectas de $Q$ tienen a lo sumo tres puntos. Estas notas llaman a eso "$Q$ pavimento";

Entonces la configuración cumple Stanley para todo $n$ y todos los pesos $w \ge a \ge 1$.

Notas sobre las hipótesis:

- Con $C = 0$ vale el Teorema A de TRES_MAS_UNO. Con $H_3 = 0$ vale IMPARES.md.
- Las rectas de $T$ pueden tener cualquier largo.
- El Lema 2 de MEZCLA da $\operatorname{rk}(Q) = 3$, y $\operatorname{rk}(T) = 3$ si $m \ge 3$. Usa (H2).
- "Pavimento" acá no es el sentido usual de matroide pavimento. Pide solo rectas cortas en $Q$.
- El Teorema 4 es asistido por cómputo. Su base usa testigos de un programa y de z3.

## 2. La cadena de la prueba

Cada fila usa las anteriores. Ninguna revisión es humana.

| paso | nota | autor | qué aporta | revisión |
|---|---|---|---|---|
| 1 | [D′](../../../continuacion-2026-11-27/informe.md) | Codex (OpenAI) | un ideal puro $G_T^0$ para toda matroide simple de rango tres | instancias de Claude, en `revision/continuacion/`: otra familia |
| 2 | [TRES_MAS_UNO.md](../TRES_MAS_UNO.md) | Antigravity | la cuadrícula: cada recta cuesta un bloque de rebajas; el Lema de Dos Caras | [Antigravity, modelo Pro](../REVISION_TRES_MAS_UNO.md): la misma familia |
| 3 | [SEGMENTOS.md](../SEGMENTOS.md), §1 | Claude Opus 5.5 | las reglas estándar (R1) a (R5) | [Claude Opus 5.5](../REVISION_SEGMENTOS.md) |
| 4 | [BANDAS.md](../BANDAS.md), §1 | Claude Opus 5.5 | las unidades y la regla (R3′) | [Claude Opus 5.5](../REVISION_BANDAS.md) |
| 5 | [MEZCLA.md](../MEZCLA.md) | Claude Opus 5.5 | cuadrícula válida más $G_Q^0$ y $G_T^0$ puros da Stanley; $G_Q^0$ con $Q$ pavimento (Lema 5) | [Claude Opus 5.5](../REVISION_MEZCLA.md) |
| 6 | [INDUCCION.md](../INDUCCION.md) | Claude Opus 5.5 | la región, el paso inductivo y la base | [Claude Opus 5.5](../REVISION_INDUCCION.md), rondas 1 a 6 |

Solo D′ tuvo un revisor de otra familia de modelos.
Cada revisión leyó la versión de su fecha. Algunas notas cambiaron después.
BANDAS, §1, define las unidades. MEZCLA, §1, define $G_Q^0$ y $G_T^0$.

## 3. La cuadrícula

La cuadrícula tiene $n$ columnas y $m$ filas. La fila $0$ va arriba. La fila $m - 1$ apoya en $Q$.
La celda $(j, i)$ lleva una rebaja: $0$, $a$, $w$, $w + a$ o $2w$.
La altura de $(j, i)$ es $(n - 1 - j)w + (m - 1 - i)a - d(j, i)$. Debe ser $\ge 0$.
Cada regla vale para todo $w \ge a$, como forma en $(w, a)$.

- (R1) $d(j, i) - d(j + 1, i) \le w$.
- (R2) $d(j, i) - d(j, i + 1) \le a$.
- (R3) Pureza. Una celda con rebaja $d > 0$ y altura no nula pide una de dos cosas.
  Pide $d(j + 1, i) = d - w$, o bien $d(j, i + 1) = d - a$.
- (R3′) Una $w$ abajo, en la columna $j \le n - 3$, es pura sin más.
- (R4) La columna $n - 1$ lleva $0$ o $a$.
- (R5) La fila de abajo lleva $0$, $w$ o $2w$.

(R3′) y (R5) piden además condiciones sobre $G_Q^0$ (MEZCLA, §1 y §5).
Con $Q$ pavimento, el Lema 5 de MEZCLA las cumple.

**Conteo.** La cuadrícula lleva $H_3$ celdas $2w$ y $C$ celdas $w + a$.
Lleva $H_3 + C + H$ celdas $w$ y $C + V$ celdas $a$.
La **clase relajada** es la de una cuadrícula con (R1) a (R5) y (R3′).
MEZCLA, §1, da el paso de una cuadrícula relajada a Stanley, con $Q$ pavimento.

## 4. La región y los tres lemas

Sea $h_3^{\max}(n, m, C, V)$ el máximo de $\sum_t \lfloor (n - 2c_t - v_t)/3 \rfloor$.
Corre sobre enteros $c_t, v_t \ge 0$, con $t = 1, \dots, m$, que cumplen:

$$\textstyle\sum_t c_t = 2C, \qquad \sum_t v_t = 2V, \qquad c_t + v_t \le m - 1, \qquad 2c_t + v_t \le n.$$

Si no hay tales enteros, $h_3^{\max}$ no está definido.

La **carga** es $3H_3 + 4C + 2H + 2V$. La **región** $R_m(n)$ reúne los vectores con:

- (a) $n \ge 4$, $H_3 \ge 1$, $C \ge 1$, $H \ge 0$ y $V \ge 0$;
- (b) $C + V \le \binom{m}{2}$;
- (c) $2C + V \le n \lfloor m/2 \rfloor$;
- (d) $3H_3 + C + H \le \binom{n}{2}$;
- (e) la carga es $\le nm$;
- (f) $h_3^{\max}(n, m, C, V)$ está definido y vale $\ge H_3$.

**Lema 1** (INDUCCION.md, §1). Sea una configuración del marco con (H2). Su vector está en $R_m(n)$.

**Lema 2** (INDUCCION.md, §2). Sea una cuadrícula relajada. Poné a su izquierda una terna, un par o una columna nula.
La cuadrícula sigue relajada. La terna da $(n + 3, m, H_3 + m, C, H, V)$.
El par da $(n + 2, m, H_3, C, H + m, V)$. La columna nula da $(n + 1, m, H_3, C, H, V)$.
La terna tiene columnas $2w$, $w$ y $0$. El par tiene $w$ y $0$. Cada columna repite su celda $m$ veces.

**Lema 3 (reducción).** Sea $n \ge 2m + 4$ y $v = (n, m, H_3, C, H, V)$ en $R_m(n)$.

- (i) Si $H_3 \ge m + 1$, vale $(n - 3, m, H_3 - m, C, H, V) \in R_m(n - 3)$.
- (ii) Si $H_3 \le m$ y $H \ge m$, vale $(n - 2, m, H_3, C, H - m, V) \in R_m(n - 2)$.
- (iii) Si $H_3 \le m$ y $H \le m - 1$, vale $(n - 1, m, H_3, C, H, V) \in R_m(n - 1)$.

*Prueba.* Sea $v'$ el vector reducido, con $n'$ columnas. Vale $n' \ge n - 3 \ge 2m + 1$.

- (a) En (i) vale $H_3 - m \ge 1$. En (ii) vale $H - m \ge 0$.
- (b) No cambia.
- (c) Por (b), $2C + V \le 2(C + V) \le m(m - 1)$.
  Si $m$ es par, $m(m - 1) \le n'm/2$, pues $n' \ge 2m - 2$.
  Si $m$ es impar, $m(m - 1) \le n'(m - 1)/2$, pues $n' \ge 2m$.
- (e) En (i), la carga y la cota bajan $3m$. En (ii), bajan $2m$. En (iii), la carga no cambia.
  Vale $3H_3 + 2H \le 3m + 2(m - 1)$ y $4C + 2V \le 4(C + V) \le 2m(m - 1)$.
  Así la carga es $\le 2m^2 + 3m - 2$. Y la cota nueva es $m(n - 1) \ge m(2m + 3)$.
- (d) Por (e), $3H_3' + C + H'$ es a lo sumo la carga de $v'$, que es $\le n'm$.
  Y $n'm \le \binom{n'}{2}$, pues $n' - 1 \ge 2m$.
- (f) Caso (i). Sean $c_t, v_t$ los enteros que dan $h_3^{\max}(n, m, C, V)$.
  Vale $2c_t + v_t \le 2(m - 1) \le n - 3$. Así sirven en $n - 3$, y cada sumando baja en uno.
  Luego $h_3^{\max}(n - 3, m, C, V) \ge h_3^{\max}(n, m, C, V) - m \ge H_3 - m$.
- (f) Casos (ii) y (iii). Repartí $2C$ y $2V$ entre los $m$ puntos, con $c_t + v_t \le m - 1$.
  Se puede, pues $2(C + V) \le m(m - 1)$. Vale $n' - 2c_t - v_t \ge n' - 2(m - 1) \ge 3$.
  Así cada sumando vale al menos 1. Luego $h_3^{\max}(n', m, C, V) \ge m \ge H_3$. $\square$

**Lema 6 (carga justa).** Sea una configuración con carga $nm$ y $V = 0$.
Sea $o(n)$ el mayor entero $\le n/3$ con la paridad de $n$. Entonces $H_3 \le m\,o(n)$.

*Prueba.* Sea $t \in T$. Sean $h_{3,t}$, $c_t$, $h_t$ y $v_t$ las rectas $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$ por $t$.
Son disjuntas en $Q$. Así $3h_{3,t} + 2c_t + 2h_t + v_t \le n$.
Cada recta $(3,1)$ o $(2,1)$ tiene un punto de $T$. Cada $(2,2)$ o $(1,2)$ tiene dos.
Así la suma sobre $t$ es la carga, $nm$. Entonces cada $t$ cumple la igualdad.
Vale $V = 0$, así $v_t = 0$. Así $3h_{3,t} = n - 2c_t - 2h_t$ tiene la paridad de $n$.
Así $h_{3,t}$ también. Con $3h_{3,t} \le n$, vale $h_{3,t} \le o(n)$. Sumá sobre $t$. $\square$

Sea $X$ el conjunto de los vectores con carga $nm$, $V = 0$ y $H_3 > m\,o(n)$.
Ninguna configuración tiene un vector de $X$.

**Lema 8 (el Lema 6 y el paso).** Sea $n \ge 2m + 4$ y $v \in R_m(n)$. Sea $v'$ el vector reducido del Lema 3.
Si $v' \in X$, entonces $v \in X$.

*Prueba.* Sean $n'$ y $H_3'$ los datos de $v'$.

- Caso (i). Vale $n' = n - 3$ y $H_3' = H_3 - m$. La carga y la cota $nm$ bajan $3m$.
  $V$ no cambia. Así $v$ tiene carga $nm$ y $V = 0$ si $v'$ los tiene.
- Sigue el caso (i). Sea $A$ el conjunto de los enteros $\le n'/3$ con la paridad de $n'$.
  Sea $B$ el de los enteros $\le n/3$ con la paridad de $n$. Sumar uno es una biyección de $A$ en $B$.
  Así $o(n) = o(n') + 1$. Luego $H_3 = H_3' + m > m\,o(n') + m = m\,o(n)$.
- Casos (ii) y (iii). Vale $H_3' = H_3 \le m$ y $n' \ge 2m + 2 \ge 6$.
  Si $n'$ es par, vale $2 \le n'/3$. Si es impar, vale $1 \le n'/3$.
  Así $o(n') \ge 1$, y $H_3' \le m\,o(n')$. Entonces $v' \notin X$. $\square$

**Lemas 5 y 7** (INDUCCION.md, §4). Descartan vectores de la región sin configuración.
El Lema 5 descarta $v_5 = (10, 9, 7, 17, 0, 0)$. El Lema 7 es una cota por punto de $Q$.
Sus pruebas son a mano y están en INDUCCION.md.

## 5. La prueba del Teorema 4

Sea $E$ el conjunto de los vectores que la base excluye: 1, 2, 12 y 8 con $m = 9, 10, 11, 12$.
Cada uno cae por el Lema 5, el 6 o el 7.

- $m = 9$: $v_5 = (10, 9, 7, 17, 0, 0)$, por el Lema 5.
- $m = 10$: $(19, 10, 54, 5, 4, 0)$ y $(19, 10, 54, 6, 2, 0)$, por el Lema 6.
- $m = 11$, Lema 7: $(10, 11, 7, 21, 2, 0)$, $(10, 11, 8, 21, 0, 0)$, $(10, 11, 8, 21, 0, 1)$, $(10, 11, 7, 21, 0, 2)$ y $(10, 11, 7, 22, 0, 0)$.
- $m = 11$, Lema 6: $(22, 11, 70, C, 16 - 2C, 0)$, con $1 \le C \le 7$.
- $m = 12$, Lema 6: $(25, 12, 88, C, 18 - 2C, 0)$, con $1 \le C \le 8$.

La misma lista está en `verifica.py`, como `EXCLUIDOS`.
Sea $P = \{v_A, v_B\}$, con $v_A = (12, 11, 12, 24, 0, 0)$ y $v_B = (12, 11, 10, 25, 0, 1)$.

- *Base.* Sea $n \le 2m + 3$. Todo vector de $R_m(n) \setminus (E \cup P)$ tiene un testigo.
  Es una cuadrícula relajada. Cada vector de $P$ tiene un eje partido: dos cuadrículas apiladas (MEZCLA, §1).
- *Paso.* Sea $n \ge 2m + 4$ y $v \notin X$. El Lema 3 da $v'$ en $R_m(n - k)$, con $n - k \ge 2m + 1$.
  Por el Lema 8, $v' \notin X$. Cada vector de $E \cup P$ cumple $n \le 2m$ o está en $X$.
  El verificador lo controla. Así $v' \notin E \cup P$, pues $n - k > 2m$.
  Por inducción, $v'$ tiene cuadrícula relajada. El Lema 2 le antepone el bloque del caso.
- *Cierre.* Sea una configuración. Por el Lema 1, su vector está en $R_m(n)$.
  Por los Lemas 5, 6 y 7, no está en $E \cup X$. Así tiene cuadrícula relajada o eje partido.
  Sea $S$ el conjunto de columnas con $2w$ abajo. Vale $|S| \le H_3 \le L_3$, por la cota 2 de TRES_MAS_UNO.
  El Lema 5 de MEZCLA da $G_Q^0$. D′ da $G_T^0$ si $m \ge 3$. Con $m = 2$, $G_T^0$ es vacío.
  El eje partido de $P$ tiene $n = 12$, $q_1 = 4$ y $q_2 = 3$.
  Cumple $q_1 \le \lfloor n/3 \rfloor$, $q_2 \le \lfloor n/3 \rfloor - 1$ y $q_1 + q_2 = 7 \le H_3 \le L_3$.
  Son las condiciones de Dos Caras (TRES_MAS_UNO, Lema 3). Con $Q$ pavimento, da $\sigma = 0$.
  MEZCLA, §1, da entonces Stanley. $\square$

## 6. El verificador mínimo

[verifica.py](verifica.py) controla la base sin z3 y sin módulos del repositorio. Usa solo la biblioteca estándar.
Lee los testigos y las cuadrículas de z3 de [segmentos/cuadriculas_z3.txt](../segmentos/cuadriculas_z3.txt).
Una línea de testigo es `n,m,H3,C,H,V;fila;…;fila`. Cada fila lleva un dígito por celda.
Los dígitos 0 a 4 son las rebajas $0$, $a$, $w$, $w + a$ y $2w$.
Un eje partido lleva `eje:m1,q1,q2` antes de sus filas.
Controla una vez la huella de `cuadriculas_z3.txt`. Para cada $m$ controla siete cosas:

1. El SHA-256 del archivo de testigos coincide con su huella.
2. Cada cuadrícula cumple (R1) a (R5), (R3′), las alturas y el conteo.
3. Un eje partido cumple las reglas estándar, los datos de Dos Caras y el conteo.
   Su vector está en $P$. Cada vector de $P$ tiene su eje.
4. El vector de cada testigo está en $R_m(n)$, con $4 \le n \le 2m + 3$.
5. Los vectores de $R_m(n)$ sin testigo son exactamente los de $E$.
6. Cada vector de $E$ cumple la hipótesis de su lema.
   Lema 5: es $v_5$. Lema 6: está en $X$. Lema 7: viola la cota (g).
7. Cada vector de $E \cup P$ cumple $n \le 2m$ o está en $X$. El paso usa este hecho.

Una línea ilegible da una falla, y el programa sigue.

**Resultado** ([verifica_m2a12.out](verifica_m2a12.out)). La versión final pasó con $m = 2$ a $12$: `TODO PASA`.
Tardó unos 17 minutos. Las huellas coinciden. Ninguna cuadrícula falla.
Con cada $m$, los vectores con testigo y los excluidos dan la región exacta.
La tabla de la §7 da las cifras.
Las líneas de z3 repiten vectores que ya tienen testigo: 7, 19, 69 y 51 con $m = 9$ a $12$.
Los dos ejes de $m = 11$ son los de $v_A$ y $v_B$.

**Controles del verificador** ([prueba_verificador.py](prueba_verificador.py), con módulos del repositorio).
Su salida está en [prueba_verificador.out](prueba_verificador.out).

- Compara sus reglas con las del repositorio. Usa testigos con cero, una o dos celdas cambiadas.
  Hubo 38.480 casos y 38.480 acuerdos. Con ejes partidos de prueba hubo 2.133 casos y 2.133 acuerdos.
- Compara la cota (g) con `segmentos/no_realizables.py`. Usa ocho vectores fijos y una muestra de 431.
  No hubo desacuerdos. En la muestra, 415 la cumplen y 16 la violan.
- Prueba las listas $E$ y $P$ con ocho errores plantados. Atrapa los ocho.
- Daña copias de los testigos de $m = 4$ y $m = 5$. Corre con la huella de la copia dañada.
  Una celda cambiada falla por reglas y cobertura. Una línea de menos falla por cobertura.
  Un eje fuera de $P$ falla. Una línea ilegible falla. Una línea repetida pasa.
  La repetición no rompe la cobertura. Solo la huella la atrapa.

**Lo que el verificador no controla.**

- Las pruebas de los Lemas 1 a 8. Son a mano y están arriba o en INDUCCION.md.
- La búsqueda de z3: solo controla las cuadrículas que z3 halló.
- El paso de la cuadrícula a Stanley: D′, TRES_MAS_UNO y MEZCLA.

## 7. Huellas y comandos

Los testigos pesan unos 850 MB comprimidos. No están en el repositorio.
La huella es el SHA-256 del contenido sin comprimir. Está en [segmentos/testigos_huellas.txt](../segmentos/testigos_huellas.txt).
Los testigos se hicieron con Python 3.12.7 y z3-solver 5.4.1.0. Otra versión de z3 puede dar otras cuadrículas.
Entonces cambia la huella. Los controles 2 a 7 no dependen de ella.
Los testigos de $m \le 5$ están en [testigos/](testigos/). Publicar los demás queda pendiente.

| $m$ | líneas | región | excluidos | ejes | SHA-256 (primeros 16 dígitos) |
|---|---|---|---|---|---|
| 2 | 15 | 15 | 0 | 0 | `c8da10a7c47a2e29` |
| 3 | 476 | 476 | 0 | 0 | `09fd4dbbf8abe495` |
| 4 | 4.984 | 4.984 | 0 | 0 | `b0c64d36b8583274` |
| 5 | 31.048 | 31.048 | 0 | 0 | `313bfc700de928c1` |
| 6 | 139.225 | 139.225 | 0 | 0 | `97b990c1464cfcf5` |
| 7 | 499.527 | 499.527 | 0 | 0 | `4bbca67146897e36` |
| 8 | 1.520.886 | 1.520.886 | 0 | 0 | `0025fafc56a3a73e` |
| 9 | 4.082.116 | 4.082.117 | 1 | 0 | `4ecec27cfdd6fc40` |
| 10 | 9.917.590 | 9.917.592 | 2 | 0 | `caa2342f8b95f389` |
| 11 | 22.211.016 | 22.211.028 | 12 | 2 | `1a352facbf3851ac` |
| 12 | 46.513.707 | 46.513.715 | 8 | 0 | `1d578afd39f086ab` |

Rehacer los testigos (desde `segmentos/`; $m = 12$ tarda unas seis horas):

```
python3 bloques.py base 12 testigos_m12.gz
```

Verificar (desde `paquete/`). La primera línea usa los testigos de esta carpeta:

```
python3 -B verifica.py testigos 2 3 4 5
python3 -B verifica.py CARPETA_DE_TESTIGOS 2 3 4 5 6 7 8 9 10 11 12
python3 -B prueba_verificador.py CARPETA_DE_TESTIGOS
```

## 8. Lo que no está probado

- La conjetura de Stanley en corrango tres, en general.
- La mezcla con $m \ge 13$. La base crece con $m$. CONO.md, §3.5 y §3.6, muestra dos obstáculos.
- La base con $m = 13$ no cierra. Tres vectores realizables no tienen cuadrícula relajada ni eje partido. Ver INDUCCION, §5.
- $Q$ con rectas de cuatro puntos o más. MEZCLA, §8, lo deja abierto.
- Las rectas $(1,3)$ junto con las $(3,1)$.
- Nada de esto tiene revisión humana. Las revisiones son de modelos de lenguaje.
- Solo D′ tuvo revisión de otra familia de modelos. TRES_MAS_UNO, SEGMENTOS, BANDAS, MEZCLA e INDUCCION no la tuvieron.

## 9. Dónde leer lo que falta

El paquete no se sostiene solo. Estas piezas están en otras notas:

- La expansión ponderada, su dual y el ideal 3D: TRES_MAS_UNO, enunciado y §1.
- Por qué una recta cuesta un bloque de rebajas: TRES_MAS_UNO, Lema 1.
- Por qué basta el conteo: TRES_MAS_UNO, identidad (1).
- $G_Q^0$, $G_T^0$ y las unidades: MEZCLA, §1, y BANDAS, §1.
- El Lema 5 de MEZCLA, con $S$, $K$ y $L_3$: MEZCLA, §5.
- El Lema de Dos Caras y $\Gamma(m_1, m_2)$: TRES_MAS_UNO, Lema 3, y MEZCLA, §1.
- Lo que afirma D′: el informe del 27 de noviembre, §1 a §4.
- Las pruebas de los Lemas 1 y 2: INDUCCION, §1 y §2.
- Un ejemplo chico de cuadrícula con su vector: MEZCLA, §5.
