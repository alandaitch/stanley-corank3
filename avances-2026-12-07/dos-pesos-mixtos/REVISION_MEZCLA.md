# Revisión de MEZCLA.md

11 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [MEZCLA.md](MEZCLA.md) en su versión de 273 líneas. Los números de línea remiten a esa versión. Llamo probado a lo que tiene prueba a mano. Llamo comprobado a lo que sale de un cómputo finito.

## 1. Qué leí

- [MEZCLA.md](MEZCLA.md), entera.
- [TRES_MAS_UNO.md](TRES_MAS_UNO.md): §1 y §2, con los Lemas 1 a 4. Leí también §3, §4.1, §4.2 y la obstrucción de la §6.
- [BANDAS.md](BANDAS.md): §1 y §3.
- [SEGMENTOS.md](SEGMENTOS.md): §1 y §9.
- [UNIDADES.md](UNIDADES.md): Resultados.
- [IMPARES.md](IMPARES.md): el teorema del principio.
- [RESULTADO.md](RESULTADO.md), §2: la serie por soportes.
- [REVISION_UNIDADES.md](REVISION_UNIDADES.md), como modelo de formato.

Escribí mi verificador desde esos textos. No importé `control_tres_mas_uno.py` ni `segmentos/mezcla.py`. Leí los registros `segmentos/mezcla_*.log` para cruzar la §6. Tomé de ellos las rectas de las siete configuraciones de la §6. Leí [segmentos/mezcla.py](segmentos/mezcla.py) el 11 de diciembre a las 13:16. Para entonces había escrito todos mis programas. No los cambié después. Algunas corridas terminaron después de esa hora. Después corrí `mezcla.py` como caja negra en dos modos: `obstaculo` y `pavimento 13`.

## 2. Dictamen

No hallé errores. Revisé a mano las pruebas de los Lemas 1, 2 y 5. Revisé también la Proposición 4, los Corolarios 3 y 6 y el Teorema 8. Son correctas. El Corolario 3 pide una hipótesis más (M2). La lógica del Teorema 7 es correcta. Mi código reproduce su parte finita.

Mi verificador no halló fallas. Recorrió 5.086.003 cuadrículas válidas para el Lema 1. Recorrió los 5.765.760 llenados de la Proposición 4. Reprodujo los 71.728 casos del Lema 5. Reprodujo la clase de los 6.073 vectores del filtro del mapa. Controló la construcción del Teorema 8 en 868.988 vectores. Controló ideales 3D en 18 casos de configuración y cuadrícula. Usó ocho pares $(w, a)$ en cada caso.

Hallé tres fallas menores. M1: el recorrido del Teorema 8 no es "todo vector con (N1)". M2: al Corolario 3 le falta una hipótesis. M3: la §9 no alcanza para reproducir la §6. Las observaciones van de O1 a O13. Ninguna invalida una prueba.

| afirmación | dictamen | base |
|---|---|---|
| (R1) a (R5), (R3′) y (R3″), §1 | correcto; ver O3 | coinciden con TRES_MAS_UNO, §1.1 y Lema 2, con BANDAS, §1, y con SEGMENTOS, §1 |
| $\sigma = 0$ con $Q$ pavimento | correcto | TRES_MAS_UNO, Lema 3, caso 1 |
| Lema 1 (§2) | correcto; ver O1 y O2 | probado; comprobado en 5.086.003 cuadrículas con $n, m \le 5$ y en 20.000 al azar |
| Lema 2 (§3) | correcto | probado; comprobado en 6.073 vectores; (4)-(5) coincide con programación dinámica |
| Corolario 3 | correcto con una hipótesis más | probado; M2 |
| Proposición 4 (§4) | correcto | probado; comprobado en los 5.765.760 llenados de $2 \times 8$ |
| Ejemplo de la §5 | correcto | a mano; reglas e ideal 3D con ocho pares |
| Lema 5 (§5) | correcto; ver O4 | probado; comprobado en 71.728 casos, con tres elecciones cada uno |
| Corolario 6 | correcto; ver O5 | probado; comprobado en los cinco espacios clásicos |
| Teorema 7 (§6) | correcto; ver O6, O7 y O12 | probado a partir del mapa; el mapa, comprobado con mi código |
| Tabla de la §6 | reproducida | vectores, filtro y clases coinciden en cada $(n, m)$ |
| Siete ideales de la §6 | reproducidos | mi cuadrícula, mi $G_Q^0$, mi $G_T^0$ y mi serie |
| Teorema 8 (§7) | correcto; ver M1 | probado; comprobado en 868.988 vectores con $n \le 200$ |
| Ideales de la §7 | reproducidos | diez configuraciones; siete realizaciones son mías |
| Citas | correctas; ver O4 a O6 | leí cada pasaje citado |
| Reproducción, §9 | incompleta | M3 y O10 |
| Estilo | 35 frases de más de 15 palabras | O13 |
| Privacidad | correcta | sin rutas absolutas; solo el encabezado habitual de las notas |

## 3. Las pruebas

### Marco (§1)

Las reglas coinciden con sus fuentes.

- (R1) y (R2) son las desigualdades (2) de TRES_MAS_UNO, §1.1.
- (R3) es la pureza de TRES_MAS_UNO, §1.1, y de SEGMENTOS, §1.
- (R4) es el Lema 2 (3) de TRES_MAS_UNO.
- (R5) sigue del Lema 2 (4) de TRES_MAS_UNO y de la pureza. El lema admite abajo toda rebaja $\le w$. Con $2w$ pide omitir la unidad. La línea 43 excluye $a$ y $w + a$ por pureza. Revisé ese argumento. Una $a$ abajo pediría $(j, n - 2 - j, 0)$ en $G_Q^0$. Ese punto tiene grado $n - 2$. Una $w + a$ abajo no puede usar la unidad: el Lema 2 (4) la excluye. Así pide una $a$ a su derecha.
- (R3′) es la cuenta de BANDAS, §1.
- (R3″) es la misma cuenta en la pieza de $T$. La esquina de $(n - 1, i)$ cae en el bloque $(0, m - 3 - i, i)$. TRES_MAS_UNO, §4.2, la usa con $i = 0$.
- El conteo de la línea 33 sale de los bloques del Lema 1 de TRES_MAS_UNO.
- El caso 1 del Lema 3 de TRES_MAS_UNO da $\sigma = 0$ con $Q$ pavimento.

La altura no negativa no figura entre las reglas. Las reglas la implican (O3).

### Lema 1

La prueba es correcta. Revisé cada celda que cambia. Revisé también cada celda cuya pureza usaba una celda cambiada. Las dos celdas nuevas tienen altura no negativa: $i \le m - 2$ y $c \le n - 2$.

La hipótesis (b) sigue de (a) (O1). Mi recorrido lo confirma: (b) nunca falla sola.

La línea 70 no define "no se tocan". Mi control usa pares sin celdas comunes. Con esa lectura, la conversión sucesiva vale (O2).

`lema1.py` genera cuadrículas válidas con (R3′) y (R3″). Convierte cada par que cumple (a), (b) y (c). Controla las reglas, las unidades y el conteo. Convierte también series de pares sin celdas comunes, en orden al azar.

| corrida | cuadrículas | pares | series | fallas |
|---|---|---|---|---|
| `exhaustivo 5 5` | 5.086.003: todas con $n, m \le 5$ | 2.401.550 | 1.592.405 | 0 |
| `azar 7 20000 10 8` | 20.000, con $n \le 10$ y $m \le 8$ | 26.843 | 13.265 | 0 |

Control negativo. El recorrido exhaustivo tiene 1.970.465 pares con alguna hipótesis falsa. Todos dan una cuadrícula inválida o con otras unidades.

### Lema 2 y Corolario 3

Las cuatro cotas son correctas. La cota 2 de TRES_MAS_UNO incluye $H_3 \le L_3(Q)$. Su prueba vale igual con rectas $(2,2)$. El argumento de rango de la línea 83 es correcto.

`lema2.py` calcula $\Phi$ por programación dinámica. Coincide con (4)-(5) de TRES_MAS_UNO en 6.336 casos. Ningún vector del filtro de la §6 viola las cotas. Son 6.073 vectores.

El Corolario 3 usa ideales que el enunciado no da (M2). Con esa hipótesis, la prueba es correcta.

### Proposición 4 y el ejemplo de la §5

La prueba es correcta. Revisé cada paso.

- El $2w$ va abajo. Arriba pediría debajo una rebaja $\ge 2w - a$.
- La cuenta $3 + 2k \le 8$ usa ceros distintos. Cada $w$ tiene su propia vecina derecha.
- La igualdad $k = 2$ sale de $6 - k \le 2 + k$. Así las grandes de las dos filas se aparean.
- La celda sobre el $2w$ no tiene sucesor. Su vecina derecha es grande.

La prueba no usa las columnas $3t$ del Lema 3. Solo usa $j \le 5$, que sale de la altura. El caso del eje partido no usa columnas. Así vale la segunda frase de la proposición.

`obstaculo.py` recorre los 5.765.760 llenados de $2 \times 8$ con el conteo. Ninguno es una cuadrícula única estándar. Ninguno es un eje $\Gamma(1, 1)$ estándar. Con (R3′) hay 1.084 cuadrículas válidas. El espacio de la §4 es lineal, de rango tres y pavimento.

El ejemplo de la §5 es correcto. Lo revisé a mano y con mi control de reglas. Su $G_Q^0$ es puro y tiene la serie de $Q$. Su ideal 3D pasó mi control con ocho pares $(w, a)$.

### Lema 5 y Corolario 6

La prueba es correcta. La pureza en grado $d - 1$ cubre los dos casos. El conteo también vale: $|A \setminus (R \cup X)| \ge \lceil 2|A|/3 \rceil - \max(|S| - 1, 0)$. La tabla de la línea 136 es correcta. La desigualdad para $n \ge 8$ también: las raíces de $n^2 - 9n + 12$ son menores que 8.

La coloración es la del Lema 3 de TRES_MAS_UNO, caso 1 (O4). El Lema 5 agrega dos cosas. Borra solo fuera de la cara $z = 0$. Protege con $X$ las columnas vecinas de $S$.

| corrida | casos | resultado |
|---|---|---|
| `barrido 13 2` | 71.728 pares $(L_3, S)$ con $n \le 13$; tres construcciones por caso | 0 fallas |
| `cota 12` | 43.440 casos con $L_3 \le \lceil 2\lvert A \rvert/3 \rceil$ | 0 fallas |
| `negativos 10`, borra primero de $R$ | 4.390 | 633 fallas |
| `negativos 10`, borra primero $X$ | 2.350 | 2.350 fallas |

La cota es justa para la construcción. Con $S$ vacío falla desde $L_3 = \lceil 2|A|/3 \rceil + 1$. El recorrido de la nota cuenta $L_3 = 0$. Con $L_3 \ge 1$ son 71.718 casos.

El Corolario 6 es correcto. BANDAS, §3, prueba la equivalencia que usa. Con $n \ge 4$, el único casi lápiz pavimento tiene $n = 4$. Allí F′ no aplica, y el corolario vale igual. `pavimento.py clasicos` arma el $G_Q^0$ con la cara $F$ en los cinco espacios. Controla también que $G'$ sea puro con la serie $h'$.

### Teorema 7

La lógica es correcta. Toda configuración del rango cumple los conteos y el filtro. Cada clase da una cuadrícula con los ideales que pide. La clase relajada usa el Lema 5 y D′. La cota $|S| \le H_3 \le L_3$ es la cota 2 de TRES_MAS_UNO. La línea 184 dice que z3 impone $S \cap K = \emptyset$. Vale siempre (O7). La clase eje robusto usa que $\sigma$ depende solo de $Q$ (O12).

Rehice el mapa con mi código.

- `mapa.py conteo`: los vectores y el filtro coinciden con los registros en cada $(n, m)$. Son 6.414 vectores; 341 quedan fuera.
- `mapa.py clases`: mi clase una coincide en los 5.589 vectores. Los otros 484 tienen cuadrícula única relajada.
- Ninguno de esos 484 tiene cuadrícula única estándar, aun con el $2w$ libre.
- `mapa.py ejes`: mi eje partido usa las hipótesis del Lema 3. Da eje robusto en los 458.
- Los 26 relajados no tienen eje con $\sigma = 0$.
- `mapa.py robustos` y `relajadas` hallan la cuadrícula única relajada. La hallan en los 458 y en los 26.
- La tabla de la línea 186 coincide con la suma de los registros.

Realizaciones. Mi codificación z3 pide solo las rectas mixtas de tres puntos o más. Fija la primera recta $(3,1)$ en $\{0, 1, 2, n\}$. Con tope de 60 s halló las mismas siete realizables. Decidió que 15 vectores no son realizables. Entre ellos están cinco de los seis que la nota decidió en dos horas. Con tope de 15 minutos decidí dos más: $(7, 5, 3, 3, 0, 7)$ y $(7, 5, 3, 4, 0, 5)$. Ninguno es realizable. Así decidí los seis de la nota. Quedan sin decidir $(7, 5, 5, 1, 0, 8)$ y $(7, 5, 5, 2, 0, 6)$, como en la nota.

Siete configuraciones sin cuadrícula estándar. `mapa.py estandar_libre` toma los siete vectores. Ninguno tiene cuadrícula única estándar con el $2w$ libre. Ninguno tiene eje partido estándar con $\sigma = 0$ o $\sigma = 2$. Probé el eje con el $2w$ libre y con las columnas del Lema 3. Así vale la frase de las líneas 16 y 199.

### Ideales 3D

Armé cada ideal con la cuadrícula central de TRES_MAS_UNO, §1.1. Agregué $G_Q$ dilatado por $w$ y $G_T$ dilatado por $a$. Calculé la serie esperada con RESULTADO.md, §2. Es una suma sobre los conjuntos de rango tres. Controlé tres cosas: ideal de orden, pureza en grado $M - 3$ y serie exacta. Usé ocho pares: $(1,1)$, $(2,1)$, $(3,1)$, $(3,2)$, $(4,1)$, $(5,3)$, $(6,5)$ y $(7,2)$.

- §6: las siete configuraciones de los registros. Controlé que sus rectas formen un espacio lineal con su vector. Usé mi cuadrícula relajada, mi Lema 5 y mi $G_T^0$. Repetí con elecciones al azar en el Lema 5, con cuatro pares. Todos los ideales son correctos. Tienen de 105 a 35.180 puntos.
- §7: la configuración de la §4, las dos rejillas con $n = 11$ y siete realizaciones mías. Estas tienen $9 \le n \le 14$. Usé mi construcción del Teorema 8. Todos los ideales son correctos. Tienen de 108 a 137.732 puntos. Mi z3 no realizó a tiempo otros dos vectores.
- §5: el ejemplo de la nota, con su cuadrícula. Lo controla `obstaculo.py`.

Mi $G_T^0$ sale de una búsqueda exhaustiva. Busco un ideal puro con la serie de BANDAS, §1. No usé D′.

### Teorema 8

La prueba es correcta. Revisé (N1), la construcción, el conteo, el lugar y las reglas.

- (N1) cuenta los puntos de $Q$ en las rectas por $t$.
- Con $k = 0$ y $t > 0$ vale $2t = 2H + 4H_3 + 4 - 2n \le H_3$, por (N1).
- Con $k \ge 1$ valen las dos condiciones de las ternas. Vale también la de las $w$ libres. Las cuentas de la línea 224 son exactas.
- (R2) vale: revisé cada tipo de celda de arriba y la celda de abajo.
- (R3′) vale con $K$. $S$ y $K$ son disjuntos: cada columna tiene una sola celda abajo.

`m2.py barrido 200` arma mi construcción en todo vector con (N1) y $5 \le n \le 200$. Controla las reglas con mi código. Las 868.988 cuadrículas son válidas. Su $K$ es el de la línea 217. Sin (R3′) fallan las 53.703 cuadrículas del recorrido de la nota con $n \le 80$. Con $n \le 80$ hay 3.145 vectores con $H_3 > \beta$. En ellos los $2w$ no caben todos abajo. Así hacen falta las ternas de arriba.

La elección $s = 4k - 1$ no es necesaria. Con $s = 4k$ la construcción vale en los 2.910 casos con $k, t \ge 1$ y $n \le 80$. No pido cambio.

### Citas

Leí cada pasaje citado. Todas las citas son correctas. Tres piden un detalle: O4, O5 y O6.

- Línea 7: UNIDADES cierra el punto 1a con $n$ impar.
- Línea 22: el Teorema A cubre $C = 0$. IMPARES cubre $H_3 = 0$. Allí cada recta mixta tiene a lo sumo dos puntos de cada grupo.
- Línea 48: TRES_MAS_UNO, §4.2, usa la unidad $(0, m - 3, 0)$ en la celda $(n - 1, 0)$.
- Línea 123: con $Q$ pavimento, la fórmula de BANDAS, §1, resta $L_3$ en grado $n - 3$. No resta en otros grados.
- Línea 149: BANDAS, §3, prueba la equivalencia con la cara $F$.
- Línea 151: BANDAS, §3, nombra los cinco espacios.
- Línea 184: la cota 2 de TRES_MAS_UNO incluye $H_3 \le L_3(Q)$.
- Línea 240: por BANDAS, §1, una recta de cuatro puntos resta 1 en grado $n - 4$.
- Línea 242: TRES_MAS_UNO, §6, registra la obstrucción módulo 3.

### Lo que no revisé

- Las pruebas de los Lemas 2 a 4 de TRES_MAS_UNO. Revisé solo el caso 1 del Lema 3. Leí el caso 2 para ver de qué depende $\sigma$.
- El Teorema A y la construcción D′. La nota los cita.
- El programa `control_tres_mas_uno.py`. No lo usé.
- La realizabilidad de $(7, 5, 5, 1, 0, 8)$ y $(7, 5, 5, 2, 0, 6)$. El Teorema 7 no la necesita.

## 4. Hallazgos

### M1. El recorrido del modo `m2` (línea 230)

Gravedad: menor. No toca la prueba.

La línea 230 dice "todo vector con (N1)". Después da 868.923 vectores. Ese número tiene una cota más. `modo_m2` recorre solo $H_3 \le 2\lfloor (n - 2)/3 \rfloor$. Con (N1) sola hay 868.988 vectores. Faltan 65, por ejemplo $(7, 2, 3, 1, 0, 0)$.

La cota extra vale en toda configuración. En efecto, $h_{3,t} \le \lfloor (n - 2)/3 \rfloor$, pues $h_{3,t}$ es entero. Así el recorrido de la nota cubre toda configuración. La prueba usa solo (N1) y cubre los 868.988 vectores. Mi recorrido los controló todos, sin fallas.

Arreglo de la línea 230:

> El modo `m2` de mezcla.py arma la construcción con $5 \le n \le 200$. Recorre todo vector con (N1) y $H_3 \le 2\lfloor (n - 2)/3 \rfloor$. Toda configuración cumple esa cota, pues $h_{3,t}$ es entero. Son 868.923 vectores.

Otra opción: extendé el bucle de `modo_m2` a todo vector con (N1). Escribí entonces 868.988 vectores.

### M2. La hipótesis del Corolario 3 (líneas 10 y 85)

Gravedad: menor. El corolario no se usa después.

La prueba dice "sirven los mismos $G_Q^0$ y $G_T^0$". El enunciado no los da. Una cuadrícula válida no trae esos ideales. La línea 50 los pide aparte. Arreglo de la línea 85:

> **Corolario 3.** Sea una configuración realizable como en el Lema 2. Sea una cuadrícula válida para $(n, m, H_3, H + 2C, V)$. Supongamos que tiene $C$ pares convertibles que no se tocan. Supongamos además que hay $G_Q^0$ y $G_T^0$ puros con las series de $Q$ y $T$. Deben contener las unidades que usa la cuadrícula. $G_Q^0$ debe omitir las de (R5). Entonces la configuración cumple Stanley, con todo $w \ge a$.

Arreglo de la línea 10:

> - **Lema 2 y Corolario 3.** El vector $(n, m, H_3, H + 2C, V)$ cumple las cotas del Teorema A. Sea una cuadrícula válida para él, con $C$ pares convertibles que no se tocan. Con los $G_Q^0$ y $G_T^0$ de sus unidades, da Stanley (§3).

### M3. La reproducción de la §6 (líneas 199, 256 y 270)

Gravedad: menor.

- La línea 270 da una sola corrida de dos horas. La línea 195 describe ocho. Hay ocho registros `segmentos/mezcla_realiza_*.log`.
- El modo `ideal` de la línea 256 arma tres ideales, todos con $n = 8$. Uno es el de la §4. La nota no lo dice.
- Los siete ideales de la línea 199 salen del modo `mapa`. Sus registros los marcan con `ideal 3D correcto`. La nota no lo dice.

Arreglo. Reemplazá la línea 270 por estas ocho:

```
python3 segmentos/mezcla.py realiza 6 6 1 7 2 0 7200000
python3 segmentos/mezcla.py realiza 7 5 3 4 0 5 7200000
python3 segmentos/mezcla.py realiza 7 5 3 5 0 3 7200000
python3 segmentos/mezcla.py realiza 7 5 5 1 0 8 7200000
python3 segmentos/mezcla.py realiza 7 5 5 2 0 6 7200000
python3 segmentos/mezcla.py realiza 7 5 5 3 0 4 7200000
python3 segmentos/mezcla.py realiza 8 4 2 5 3 0 7200000
python3 segmentos/mezcla.py realiza 8 4 6 2 3 0 7200000
```

Agregá al final de la línea 199:

> Los registros del modo `mapa` marcan esos siete controles con `ideal 3D correcto`.

Agregá al final de la línea 273:

> El modo `ideal` controla tres configuraciones con $n = 8$. Una es la de la §4.

### Observaciones

- **O1. La hipótesis (b) del Lema 1 sobra.** Líneas 57 y 66. Sea $i \ge 1$ y valga (a). La celda $(c + 1, i - 1)$ está sobre un $0$. Por (R2) vale $0$ o $a$. Por (a) vale $0$. Por (R1), $d(c, i - 1) \le w$. Así vale (b). Arreglo opcional: agregá esta frase después de la lista.

  > La hipótesis (b) sigue de (a): con $d(c + 1, i - 1) = 0$, (R1) da $d(c, i - 1) \le w$.

- **O2. "No se tocan".** Líneas 70 y 85. La nota no lo define. La lectura correcta es "sin celdas comunes". Una conversión crea una $w + a$ en $(c, i)$ y una $a$ en $(c + 1, i)$. Solo rompen (a) o (b) de un par que comparte celdas. Arreglo: agregá después de la línea 70:

  > Dos pares **no se tocan** si no comparten celdas.

- **O3. La altura.** Las líneas 110 y 226 usan altura no negativa. Las reglas (R1) a (R5) no la nombran. Las reglas la implican. (R1) da $d(j, i) \le d(n - 1, i) + (n - 1 - j)w$. (R2) da $d(n - 1, i) \le d(n - 1, m - 1) + (m - 1 - i)a$. (R4) y (R5) dan $d(n - 1, m - 1) = 0$. Arreglo: agregá al final de la línea 43:

  > La altura no es negativa: lo implican (R1), (R2), (R4) y (R5).

- **O4. El antecedente del Lema 5.** Línea 127. La coloración por $y - z \bmod 3$ es la del caso 1 del Lema 3 de TRES_MAS_UNO. La nota no lo dice. Arreglo: agregá después de "Sea $R$ una clase de tamaño mínimo.":

  > La coloración viene del Lema 3 de TRES_MAS_UNO, caso 1.

- **O5. La frase de SEGMENTOS.** Línea 151. SEGMENTOS, §9, dice que con rectas de tres puntos la cara no está completa. El Corolario 6 muestra lo contrario para $Q$ pavimento. "Precisa" es suave. Arreglo:

  > El Corolario 6 corrige esa frase para $Q$ pavimento. Allí algún $G_Q^0$ tiene la cara entera.

- **O6. D′ sin enlace.** Líneas 184, 199 y 240. La nota nombra D′ sin enlace. Arreglo: en la línea 184, escribí "el de D′ ([informe de D′](../../continuacion-2026-11-27/informe.md))".

- **O7. $S \cap K = \emptyset$.** Línea 184. "z3 impone" sugiere una restricción extra. La igualdad vale siempre. Por (R2), todo $2w$ de arriba está sobre otro $2w$. Así $S$ son las columnas con $2w$ abajo. $K$ son columnas con $w$ abajo. Arreglo:

  > Vale $S \cap K = \emptyset$: cada columna tiene una sola celda abajo.

- **O8. Resultados.** La línea 7 dice "dos lemas generales". La nota prueba tres lemas, dos corolarios y una proposición. La línea 18 dice "Revisión. Pendiente." Arreglos:

  > Prueba tres lemas, dos corolarios y una proposición. Prueba además un teorema finito y el caso $m = 2$ para todo $n$.

  > - **Revisión.** Una instancia independiente revisó la nota ([REVISION_MEZCLA.md](REVISION_MEZCLA.md)). No halló errores. Halló tres fallas menores.

- **O9. Dos detalles del programa.** `modo_ideal_m2` prueba $(12, 2, 3, 1, 6, 0)$. Ese vector viola (N1): $9 + 12 > 20$. El registro dice `unknown`. Arreglo: cambialo por $(14, 2, 8, 1, 0, 0)$. Mi z3 lo realiza en 10 s. Además, el modo `controla` lee líneas `SIN_ESTANDAR`. Ningún registro actual las tiene. Arreglo: borrá el modo o documentalo.

- **O10. Registros.** `segmentos/mezcla_ideal.log` y `segmentos/mezcla_m2.log` conservan dos líneas del gestor de cola al principio. `segmentos/mezcla_obstaculo.log` viene de una versión anterior del modo. Dice "eje partido estándar:". El código actual imprime "eje partido estándar, sigma 0 y 2:". Corrí el modo actual: da los mismos resultados. Arreglo: regenerá `mezcla_obstaculo.log` y borrá esas cuatro líneas.

- **O11. Mismo término.** Las líneas 14 y 15 dicen "la mezcla cumple Stanley". Los Teoremas 7 y 8 dicen "la configuración". Arreglo: escribí "la configuración" en las líneas 14 y 15.

- **O12. El $\sigma$ del Lema 3.** Líneas 50 y 176. La clase eje robusto tiene dos cuadrículas, con $(q_1, q_2)$ quizá distintos. El Lema 3 se aplica a cada una con sus $(q_1, q_2)$. Si $\sigma$ dependiera de $(q_1, q_2)$, podría no servir ninguna. El enunciado del Lema 3 no lo excluye. Su prueba sí: con $q_2 > 0$, $\sigma$ depende solo de $Q$. Solo el caso 2 da $\sigma = 2$, según $k'$ y $\lambda_1^{(2)}$. La línea 50 dice "según $Q$": es correcto, pero sin razón. Arreglo: agregá después de "El lema elige $\sigma \in \{0, 2\}$ según $Q$.":

  > Con $q_2 > 0$, $\sigma$ depende solo de $Q$. Lo muestra el caso 2 de la prueba del Lema 3.

- **O13. Estilo.** Treinta y cinco frases pasan de 15 palabras. Cuento cada fórmula como una palabra. La tabla da un arreglo para cada una.

| línea | arreglo de O13 |
|---|---|
| 15 | "Sea $m = 2$ y $Q$ pavimento. Entonces la configuración cumple Stanley para todo $n$." |
| 22 | "$Q$ tiene $n$ puntos de peso $w$. $T$ tiene $m$ puntos de peso $a$, con $w \ge a$." |
| 33 | "Cada celda resta un término de la serie. El término depende solo de su rebaja (TRES_MAS_UNO, (1))." |
| 33 | "Así basta el **conteo**. Pide $H_3$ celdas $2w$ y $C$ celdas $w + a$. Pide además $H_3 + C + H$ celdas $w$ y $C + V$ celdas $a$." |
| 43 | "Con $w > a$, una $a$ abajo no tiene sucesor. Una $w + a$ abajo pediría una $a$ a su derecha." |
| 47 | "(R3′) Sea una $w$ abajo, en la columna $j \le n - 3$. Es pura si $G_Q^0$ contiene la unidad de la columna $j$." |
| 47 | "BANDAS, §1, lo prueba. El punto más alto de la celda tiene su sucesor en la pieza de $Q$." |
| 48 | "(R3″) Sea una $a$ en $(n - 1, i)$, con $i \le m - 3$. Es pura si $G_T^0$ contiene $(0, m - 3 - i, i)$." |
| 50 | "Una **cuadrícula estándar** cumple las reglas estándar. Es una cuadrícula única o un eje partido $\Gamma(m_1, m_2)$ (TRES_MAS_UNO, §1.2)." |
| 50 | "El Lema 3 de TRES_MAS_UNO (Dos Caras) fija las columnas de los $2w$. En la cuadrícula 1 son $3t$, con $t < q_1$. En la 2 son $3u + \sigma$, con $u < q_2$." |
| 50 | "Sea una cuadrícula válida. Los Lemas 1 y 2 de TRES_MAS_UNO dan un ideal puro con la serie pedida." |
| 50 | "Hace falta que $G_Q^0$ y $G_T^0$ tengan las unidades usadas. $G_Q^0$ debe omitir las unidades de (R5)." |
| 74 | "Entonces el vector $(n, m, H_3, H + 2C, V)$ cumple las cotas 1 a 4 del Teorema A. Están en TRES_MAS_UNO, §3." |
| 76 | "Sea un par de un punto de $Q$ y uno de $T$. Está en una sola recta." |
| 78 | "Una recta $(3,1)$ tiene 3 de esos pares. Una $(2,2)$ tiene 4. Las $(2,1)$ y $(1,2)$ tienen 2." |
| 81 | "Su prueba vale igual. Las rectas $(1,2)$ por un punto de $Q$ son disjuntas en $T$." |
| 83 | "Supongamos $Q$ colineal. Su recta contendría los tres puntos de $Q$ de una recta $(3,1)$." |
| 103 | "Tampoco la tiene con el $2w$ en cualquier columna de la fila de abajo." |
| 113 | "Así toda grande de la fila 0 está sobre una grande de la fila 1." |
| 123 | "Usamos la fórmula de la serie de $Q$ (BANDAS, §1). Da la serie del símplice de grado $\le d$, menos $L_3$ en grado $d$." |
| 123 | "Así sirve el símplice sin $L_3$ monomios cualesquiera de grado $d$." |
| 147 | "Entonces hay un ideal puro $G_Q^0$ con la serie de $Q$. Contiene la cara $F$ de BANDAS, §1." |
| 151 | Se arregla con O5. |
| 164 | "El modo `mapa` recorre los vectores con $H_3 \ge 1$ y $C \ge 1$. Pide tres conteos de pares:" |
| 182 | "Con un vector de las clases una o eje robusto, la cumple para todo $Q$." |
| 184 | "Vale $n \ge 4$. Los dos puntos de $Q$ de una recta $(2,2)$ no están ambos en la $(3,1)$." |
| 199 | "Arma su ideal 3D con la cuadrícula relajada. Usa el $G_Q^0$ del Lema 5 y el $G_T^0$ de D′." |
| 199 | "Controla que el ideal sea de orden y puro. Controla también su serie." |
| 217 | "$K$ tiene las columnas $c \le n - 3$ cuya $w$ de abajo tiene vecina derecha no nula." |
| 226 | "(R1) vale en las dos filas. Los saltos son $2w \to w$, $w + a \to a$ y otros $\le w$." |
| 233 | "$Q$ tiene la rejilla $3 \times 3$. Sus filas pasan por un punto de $T$. Sus columnas pasan por el otro." |
| 240 | "Sea $Q$ con una recta de cuatro puntos o más. Entonces $G_Q^0$ no contiene todo el símplice de grado $n - 4$." |
| 241 | "El Teorema 8 usa la fila de abajo con unidades. Allí una $w$ no gasta un $0$." |
| 241 | "Hace falta llevar esa idea a $m \ge 3$. Después hay que medir la capacidad, como en el Teorema A." |
| 246 | "Una familia estructurada puso los bloques $(3,1)$ al pie de ternas de columnas. Encima puso segmentos de $(2,2)$ y $(2,1)$." |

## 5. Verificador propio

Está en [revision_mezcla/](revision_mezcla/). Lo escribí desde los textos de la §1.

- Cada rebaja es una forma $\alpha w + \beta a$. Una regla $\alpha w + \beta a \le 0$ vale para todo $w \ge a$ si $\alpha \le 0$ y $\alpha + \beta \le 0$.
- `revisar`, en `nucleo.py`, controla sin z3 la altura, (R1) a (R5), (R3′) y (R3″).
- `rejillas.py` codifica las reglas en z3. Cada cuadrícula que devuelve z3 pasa después por `revisar`.
- `nucleo.py` arma también el Lema 5, los ideales 3D y la serie esperada.
- La serie esperada sale de RESULTADO.md, §2. Agrupa los conjuntos de rango tres por sus puntos en $Q$ y en $T$.

| corrida | qué controla | resultado |
|---|---|---|
| `lema1.py exhaustivo 5 5` | Lema 1 en toda cuadrícula válida con $n, m \le 5$ | 0 fallas |
| `lema1.py azar 7 20000 10 8` | Lema 1 al azar, con $n \le 10$ y $m \le 8$ | 0 fallas |
| `lema2.py` | cotas del Lema 2 y fórmula de $\Phi$ | 0 violaciones |
| `obstaculo.py` | Proposición 4, ejemplo de la §5 y su ideal 3D | 0 cuadrículas estándar; ejemplo correcto |
| `pavimento.py barrido 13 2` | Lema 5 | 71.728 casos, 0 fallas |
| `pavimento.py cota 12` | conteo del Lema 5 | la cota es justa |
| `pavimento.py tabla` y `clasicos` | tabla de la §5 y Corolario 6 | coinciden; cinco espacios correctos |
| `pavimento.py negativos 10` | Lema 5 sin proteger $R$ o $X$ | 633 y 2.350 fallas |
| `mapa.py conteo` | vectores y filtro de la §6 | iguales a los registros |
| `mapa.py clases` | clase una y cuadrícula relajada | 5.589 una; 484 relajadas |
| `mapa.py ejes` | eje partido con el Lema 3 | 458 eje robusto |
| `mapa.py robustos` y `relajadas` | cuadrícula única relajada | 458 y 26 |
| `mapa.py estandar_libre` | los siete vectores | sin cuadrícula estándar |
| `realiza.py` | realizaciones de los 26 relajados | 7 realizables; 17 no realizables; 2 sin decidir |
| `ideales.py seis` y `siete` | ideales 3D | 17 casos, 0 fallas |
| `m2.py contar 200` y `barrido 200` | Teorema 8 | 868.988 cuadrículas válidas |
| `m2.py negativos 80` | Teorema 8 sin (R3′) o sin ternas arriba | 53.703 y 3.145 fallas |
| `estilo.py ../MEZCLA.md` | largo de las frases | 35 frases largas |

## 6. Comparación con `segmentos/mezcla.py`

Leí el programa después de escribir el mío.

- Las reglas coinciden con las mías. El dominio de cada celda sigue la altura. La pureza admite (R3′) y (R3″) como opciones.
- `una` usa las columnas $3t$, con $t < \min(H_3, \lfloor n/3 \rfloor)$.
- `partido` impone $q_1 \le \lfloor n/3 \rfloor$, $q_2 \le \lfloor n/3 \rfloor - 1$ y $q_1 + q_2 \le H_3$. Son las hipótesis del Lema 3, pues $H_3 \le L_3$.
- `clase_estandar` prueba $\sigma = 0$ y después $\sigma = 2$. Con $q_2 = 0$ usa $\sigma = 0$. Coincide con las clases de las líneas 175 a 177.
- El modelo por punto tiene las mismas sumas y cotas que el mío.
- `realiza` rompe la simetría como mi código.
- `patron_pavimento` es el Lema 5. `empaque` es la cota de Schönheim con la corrección de Spencer. Coincide con mis empaques para $n \le 13$.
- `grilla_m2` es la construcción de la §7. Su $K$ es el de la línea 217.
- `modo_m2` recorre solo $H_3 \le 2\lfloor (n - 2)/3 \rfloor$ (M1).
- `modo_ideal` arma tres ideales (M3).
- Sus siete pares $(w, a)$ comparten cuatro con mis ocho.
- `verifica_grilla` no controla (R3″). No hace falta: el mapa no la usa.

Corrí los modos `obstaculo` y `pavimento 13` del programa actual. Coinciden con los registros, salvo el rótulo de O10.

## 7. Reproducción

Desde `revision_mezcla/`, con Python 3 y z3:

```
python3 obstaculo.py
python3 lema1.py exhaustivo 5 5
python3 lema1.py azar 7 20000 10 8
python3 lema2.py 4 7 2 6
python3 lema2.py 8 8 2 4
python3 pavimento.py barrido 13 2
python3 pavimento.py cota 12
python3 pavimento.py tabla
python3 pavimento.py clasicos
python3 pavimento.py negativos 10
python3 mapa.py conteo 4 7 2 6
python3 mapa.py conteo 8 8 2 4
python3 mapa.py clases 4 6 2 5 120000
python3 mapa.py clases 4 6 6 6 120000
python3 mapa.py clases 7 7 2 6 120000
python3 mapa.py clases 8 8 2 4 120000
python3 mapa.py ejes 4 6 2 5 120000
python3 mapa.py ejes 4 6 6 6 120000
python3 mapa.py ejes 7 7 2 4 120000
python3 mapa.py ejes 7 7 5 6 120000
python3 mapa.py ejes 8 8 2 4 120000
python3 mapa.py relajadas 300000
python3 mapa.py robustos 120000
python3 mapa.py estandar_libre 600000
python3 realiza.py 60000 6 2 1 1 2 0 6 4 1 4 2 0 6 4 1 5 0 0 6 4 2 4 1 0 6 6 1 7 2 0 7 3 3 3 0 0 7 3 5 1 0 0 7 3 5 1 0 1 7 4 5 3 0 0 7 5 1 7 0 0 7 5 3 3 0 7 7 5 3 4 0 5 7 5 3 5 0 3 7 5 3 6 0 1 7 5 5 1 0 8 7 5 5 2 0 6 7 5 5 3 0 4 8 2 1 1 4 0 8 2 2 1 3 0 8 3 4 2 2 0 8 3 6 1 0 1 8 4 1 5 4 0 8 4 2 5 3 0 8 4 5 3 2 0 8 4 6 2 3 0 8 4 6 3 1 0
python3 realiza.py 900000 7 5 3 3 0 7 7 5 3 4 0 5
python3 ideales.py seis 120000
python3 ideales.py siete 120000
python3 m2.py contar 200
python3 m2.py barrido 80
python3 m2.py barrido 200
python3 m2.py negativos 80
python3 estilo.py ../MEZCLA.md
python3 ../segmentos/mezcla.py obstaculo
python3 ../segmentos/mezcla.py pavimento 13
```

Corré en segundo plano las corridas de más de un minuto. Las más largas son `m2.py barrido 200`, `lema1.py exhaustivo 5 5` e `ideales.py siete`. Tardan varios minutos cada una. `realiza.py 900000` tardó 18 minutos.

## 8. Archivos

Todos están en [revision_mezcla/](revision_mezcla/).

| archivo | contenido |
|---|---|
| `nucleo.py` | formas, reglas, conteo, Lema 1, ideales de orden, series, espacios lineales, Lema 5 e ideal 3D |
| `rejillas.py` | codificación z3 de las cuadrículas, del eje partido y del modelo por punto |
| `lema1.py`, `lema2.py` | Lemas 1 y 2 |
| `obstaculo.py` | Proposición 4 y ejemplo de la §5 |
| `pavimento.py` | Lema 5, su tabla, sus controles negativos y el Corolario 6 |
| `mapa.py` | cruce de la §6 con los registros |
| `realiza.py` | realizaciones con z3 |
| `ideales.py` | ideales 3D de las §6 y §7 |
| `m2.py` | construcción del Teorema 8 |
| `estilo.py` | largo de las frases |
| `lema1_exhaustivo.log`, `lema1_azar.log`, `lema2.log` | Lemas 1 y 2 |
| `obstaculo.log` | Proposición 4 y ejemplo |
| `pavimento_*.log` | Lema 5 y Corolario 6 |
| `mapa_*.log` | cruce del mapa |
| `realiza_26_t60.log`, `realiza_2_t900.log` | realizaciones |
| `ideales_seis.log`, `ideales_siete.log` | ideales 3D |
| `m2_*.log` | Teorema 8 |
| `caja_negra_mezcla.log` | los dos modos de mezcla.py que corrí |
