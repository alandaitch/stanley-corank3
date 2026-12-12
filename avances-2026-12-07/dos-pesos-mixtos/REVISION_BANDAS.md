# Revisión de BANDAS.md

8 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [BANDAS.md](BANDAS.md) en su versión de 155 líneas. Los números de línea remiten a esa versión. No leí los programas de `segmentos/`. Escribí verificadores propios desde el texto. Están en [revision_bandas/](revision_bandas/). De otras revisiones reusé solo [lib_seg.py](revision_segmentos/lib_seg.py). Lo usé en el modelo por punto y en un control cruzado de DS′.

Separo lo probado de lo comprobado. "Probado" indica una prueba a mano. "Comprobado" indica un cómputo finito.

## Dictamen

- **Pruebas.** La §1, el Lema F, la equivalencia y el Teorema S″ son correctos. Revisé cada prueba a mano. No hallé huecos.
- **Errores.** Hallé dos errores de enunciado. No tocan ninguna prueba.
  - E1. La línea 9 enuncia el Lema F para todo $G_Q^0$. La §2 prueba solo que existe uno.
  - E2. La Conjetura F′ falla en el casi lápiz. Allí $h' = 0$, que no es O-sucesión.
- **Teorema S″.** La búsqueda adversaria no halló violaciones locales en 96 tableros. Cubren $n \le 9$ y $m \le 13$. Para el multiconjunto, z3 dio unsat en 54 de 56 tableros con $n m \le 40$. Tampoco fallaron 2638 soluciones al azar. Los controles negativos muestran que cada condición de DS″ hace falta. Hay una exclusión redundante (O16). Cada unidad pedida también hace falta.
- **Cobertura.** Con $n = 5$ y $n = 7$, DS″ resuelve los 16.762 vectores del rango. DS′ falla en cinco. Dos están fuera de la familia del Lema H0 (O15). Una muestra de 1200 vectores con $n = 9$ da un fallo más de DS′.
- **Ideales 3D.** Pasaron 68 ideales completos, con 1.053.179 monomios. Diez controles negativos fallan como se espera.
- **Conjetura F′.** Repetí la evidencia de la nota. Además recorrí todo perfil posible con $n \le 17$. Con la corrección de E2, la conjetura vale ahí. Para $n$ general sigue abierta.
- **Estilo.** Dos frases superan 15 palabras. Cinco términos tienen dos sentidos o un sinónimo.

Recomiendo aceptar la nota tras corregir E1, E2 y las observaciones.

## 1. Errores

### E1. La línea 9 enuncia el Lema F para todo $G_Q^0$

La segunda frase de la línea 9 dice:

> Entonces un $G_Q^0$ puro con la serie de $Q$ contiene toda la cara $z = 0$ (§2).

La frase se lee como un enunciado universal. Esa lectura es falsa. La §2 prueba solo la existencia.

*Contraejemplo.* Llamo **casi lápiz** a $n - 1$ puntos en una recta y un punto $e$ fuera. El punto $e$ es bueno. La serie es $h_i = i + 1$. La cara $y = 0$ es un ideal puro con esa serie: $\{(x, 0, z) : x + z \le n - 3\}$. No contiene $(0, n-3, 0)$. Lo comprobé para $4 \le n \le 10$ (`conjetura_f.py control`).

*Corrección.* Reemplazá esa frase por esta:

> Entonces existe un $G_Q^0$ puro con la serie de $Q$ que contiene $F$ (§1, §2).

Agregá las hipótesis de la §2: $Q$ simple y $n \ge 3$. Con ellas, un punto bueno ya obliga a rango tres.

### E2. La Conjetura F′ falla en el casi lápiz

La conjetura de las líneas 10 y 59 abarca todo $Q$ simple de rango tres. Pide que $h'$ sea O-sucesión pura.

Sea $Q$ un casi lápiz con $n \ge 4$. Su única recta larga tiene $n - 1$ puntos. La fórmula de la línea 56 da $h'_i = \binom{i+2}{2} - \binom{i+2}{2} = 0$. Una O-sucesión empieza en $h'_0 = 1$. Luego $h'$ no es O-sucesión pura. Sin embargo, $G_Q^0 = F$ existe: es el caso 1 del Lema F. Allí $G'$ es vacío.

Es el único caso con $h'_0 = 0$. En efecto, $h'_0 = h_1 - 2 = 1 - r$. Aquí $r$ cuenta las rectas de $n - 1$ puntos. Con $Q$ simple de rango tres, $r = 1$ solo en el casi lápiz. El recorrido de perfiles de la §3.3 lo confirma. Halló un perfil con $h' = 0$ por cada $n$: el casi lápiz.

La equivalencia de la línea 55 sigue valiendo si $G'$ puede ser vacío.

*Corrección.* Reemplazá el enunciado de la línea 59 por este:

> Sea $Q$ simple de rango tres, no casi lápiz. Entonces $h'$ es una O-sucesión pura. En el casi lápiz vale $h' = 0$ y $G_Q^0 = F$.

Ajustá igual la línea 10.

## 2. Observaciones

**O1. Línea 10: "z3 la confirmó".** Un cómputo finito no confirma una conjetura. Escribí "z3 la comprobó en 165 espacios".

**O2. Línea 11: validez condicional.** La frase "Toda solución de DS″ da una cuadrícula válida" omite una hipótesis. La validez exige las unidades de $U$ en $G_Q^0$. La frase siguiente nombra las unidades, pero no como hipótesis. La frase "vale Stanley si $Q$ tiene un punto bueno" también omite una. Exige una solución de DS″. Propuesta:

> Toda solución de DS″ da una cuadrícula válida si $G_Q^0$ contiene sus unidades.

**O3. Línea 23: unidades y cara.** Las unidades son los puntos de grado $n - 3$ de $F$. $F$ es el ideal que generan. Propuesta:

> Las unidades son los puntos de grado $n - 3$ de la cara $F$.

**O4. Línea 57: la serie $h'$ es virtual.** Según la nota, $h'$ es el vector de $n - 1$ puntos con iguales rectas largas. Esos puntos pueden no existir. En Fano harían falta seis puntos con siete rectas de tres. Seis puntos admiten a lo sumo cuatro rectas de tres. Propuesta:

> $h'$ coincide con la fórmula de la §1 para $n - 1$ puntos.

La misma línea dice "y al revés". Un maximal de $G_Q^0$ en $F$ no viene de $G'$. Propuesta:

> Un maximal de $G_Q^0$ con $z \ge 1$ da un maximal de $G'$.

**O5. Línea 61: control negativo trivial.** Cuatro unidades no caben en $h_3 = 3$. El control falla por conteo, sin búsqueda. Además, ningún $Q$ tiene la serie $(1,3,6,3)$. Pediría siete rectas de tres sobre seis puntos. Propongo un control no trivial. La serie $(1,3,6,10,7)$ admite un ideal puro. Con $F$ no lo admite: $h' = (1,3,6,2)$ no es O-sucesión pura. El conteo no lo excluye. Mi buscador y z3 coinciden (`conjetura_f.py control`).

**O6. Línea 63: Obstáculo.** El párrafo usa "pisos", "ladrillos" y "masas" sin definirlos. D′ define piso y ladrillo en su §4. D′ no usa "masa": usa $W_s = n - s$. El argumento de Fano es de paridad: 5 y 3 son impares. Decilo. La frase "Solo el primer piso puede dar una cara completa" no tiene prueba aquí. Probala o citá dónde está.

**O7. Línea 69 y §5: por qué $s_k \ge 2$ con colgante.** La prueba del Teorema S″ no usa esa condición en forma explícita. La condición protege el colgante. Con $s_k = 1$, la $2a$ del colgante quedaría sobre la $w + a$ de la banda. Perdería el $a$ de abajo y no sería pura. Agregá esa frase a la prueba. Dos controles negativos lo confirman (§3.4).

**O8. Líneas 81 y 99: "alta" sin definir.** BANDAS usa "alta" sin definirla. SEGMENTOS la define dentro de una prueba, en su línea 145. Allí alta es una rebaja $w$ o $w + a$. Con esa definición, la línea 81 es vacía: la banda solo tiene $w + a$ y $w$. La segunda frase de la línea 99 también es vacía. A la izquierda de la banda está la $S$ de $L_k$, sin $2a$. Definí "alta" o borrá las dos frases.

**O9. Línea 85: hipótesis del Teorema S″.** El enunciado dice "Supongamos que $G_Q^0$ contiene...". No dice qué es $G_Q^0$. Propuesta:

> Sea $G_Q^0$ un ideal puro con la serie de $Q$. Supongamos que contiene la unidad de cada columna de $U$.

**O10. Línea 91: la celda sobre la banda.** La nota acota esa celda por $w + a$. La cota alcanza. En toda solución de DS″ esa celda vale $0$. Con $s_k \ge 2$ es el $0$ de un frente. Si no, es el último $0$ de la zona de $R_k$. z3 lo comprobó en 77 tableros (`celda_sobre_banda.py`). Escribir "$0$" simplifica la prueba.

**O11. Línea 103: "vale Stanley siempre".** La frase se lee como Stanley para toda configuración. Significa "para toda solución de DS″ con $C \ge 1$ y $V_3 \ge 1$". Escribilo así.

**O12. Línea 103: el primer caso del Corolario no amplía DS′.** Sea $U \subseteq \{n - 3\}$. Una banda del par $k \le p - 2$ pide la unidad $2k$. Vale $2k \ne n - 3$: con $n$ par por paridad, con $n$ impar porque $2k \le n - 5$. Luego solo queda la banda del par $p - 1$ con $n$ impar. Esa banda coincide con la cadena es de DS′. Así DS″ con $U \subseteq \{n - 3\}$ es DS′. El caso repite el Teorema S de SEGMENTOS. Decilo, o quitá el caso.

**O13. Línea 139: la idea de existencia.** La frase "Sus $k^*$ cuadrados salen de $k^*/2$ bandas" choca con la línea 79. Allí cada banda suma un cuadrado. Explicá cómo $k^*/2$ bandas dan $k^*$ cuadrados. Indicá en qué columna va $q^*$. La frase "basta DS′" no tiene prueba. El Teorema P vale solo para $n$ par. Enlazá SEGMENTOS, §8.

**O14. Línea 141: referencia vieja.** El caso $n$ par con $H + V \ge 1$ está en SEGMENTOS, §9. La §8 es el Teorema P.

**O15. Líneas 12 y 125: DS′ falla fuera de la familia del Lema H0.** La nota cita solo esa familia y el exceso. Mi cobertura halló más vectores sin solución de DS′:

- $(7,11,1,15,0,5)$, con $H = 1$ y holgura $0$;
- $(7,13,0,18,0,6)$, con $H = 0$ y holgura $1$;
- $(9,11,2,20,0,5)$, con $H = 2$ y holgura $0$, en la muestra de $n = 9$.

El modelo de DS′ de REVISION_SEGMENTOS coincide en cada caso. DS″ los resuelve, con $|U| \ge 3$. Citalos en la §6.

**O16. Línea 75: una exclusión redundante.** La frase "El arreglo ew excluye esa banda" se sigue de las definiciones. El arreglo ew exige que $L_{p-1}$ termine en $H$ (SEGMENTOS, línea 48). La banda exige que termine en $S$. Mi control lo confirma: quitar la exclusión no da violaciones. Presentala como consecuencia.

**O17. Estilo.**

- La línea 32 tiene 16 palabras. Propuesta:
  > Un punto $e \in Q$ es **bueno** si ninguna recta por $e$ tiene tres puntos de $Q$.
- La línea 61 tiene 18 palabras. Propuesta:
  > Lo halló en cinco espacios sin punto bueno. Son Fano, $\mathrm{AG}(2,3)$, Pappus, Möbius–Kantor $8_3$ y Desargues.
- "Vector" tiene dos sentidos. Es una serie en las líneas 10, 26, 38, 55, 57 y 61. Es $(n, m, H, C, V, V_3)$ en las líneas 12, 121 y 125. Usá "serie" para $h$ y $h'$. Reservá "vector" para $(n, m, H, C, V, V_3)$, como SEGMENTOS.
- "Serie" y "vector" nombran el mismo objeto, por ejemplo en las líneas 26 y 55. Elegí uno.
- "Banda" tiene otro sentido en SEGMENTOS, §7: la banda de ternas. Aclaralo en la §4.
- "Unidad" es un punto de $F$. "Unitario" (línea 34) viene de TRES_MAS_UNO. BANDAS no lo define. Definilo o quitalo.
- La cara tiene cuatro nombres: "cara $z = 0$", "toda la cara", "cara completa" y $F$. Usá "la cara $F$".

## 3. Lo que la revisión comprobó

### 3.1 Punto 1: unidades y fórmula de $h$ (§1)

*Probado.* La esquina de una $w$ en $(j, m-1)$ tiene los tres sucesores de la nota. El sucesor en $z$ cae en $G_Q + A e_z$ si y solo si $(j, n-3-j, 0) \in G_Q^0$. Basta la regla de la dilatación: $(x, y, z) \in G_Q$ si y solo si $(\lfloor x/w \rfloor, \lfloor y/w \rfloor, \lfloor z/w \rfloor) \in G_Q^0$.

*Comprobado* (`unidades_formula.py`).

- Fórmula de $h_i$: 700 espacios lineales al azar de rango tres, con $4 \le n \le 13$. El conteo directo coincide en los 700. Ese conteo recorre subconjuntos. Pasa del vector $f$ del dual a la serie $h$.
- Mecanismo: 710 casos en el ideal 3D, con $(w, a)$ hasta $(7, 2)$ y $G_Q^0$ al azar. La nota predice cuándo la esquina es maximal de grado bajo. Eso ocurre si $d_{j+1,m-1} \ne 0$ y falta la unidad. La predicción acierta en los 710. El sucesor en $y$ nunca está en el ideal.

### 3.2 Punto 2: Lema F (§2)

*Probado.* Revisé la prueba paso a paso.

- Caso 1. $e$ es colazo de $M$, luego lazo de $N$. Quitar un lazo no cambia la serie. $M/e = U_{2,n-1}$ porque $e$ es bueno.
- Caso 2. $e$ no es lazo ni colazo de $N$. Vale $h_N(t) = h_{N-e}(t) + t\, h_{N/e}(t)$. Sale de $h_N(t) = t^r T_N(1/t, 1)$ y del borrado y la contracción de Tutte.
- El Teorema A de D′ aplica a $N/e = (M - e)^*$. Su dual $M - e$ es simple de rango tres.
- $F \cup (G' + e_z)$ es ideal, puro y cuenta bien. Los maximales de $F$ siguen maximales. En efecto, un punto con $z \ge 1$ cumple $x + y \le n - 4$.

*Comprobado* (`lema_f.py`), en 900 espacios al azar con $3 \le n \le 12$.

- Identidad del caso 2: 595 puntos buenos. Identidad del caso 1: 409 puntos buenos. Todas coinciden con el conteo directo.
- Construcción explícita: 200 ideales $F \cup (G' + e_z)$. $G'$ sale de mi buscador por programación lineal entera. Los 200 pasaron cierre, pureza y serie.
- Contraste: con un punto malo, la identidad falló en los 804 casos. El control distingue.

### 3.3 Punto 3: equivalencia y Conjetura F′ (§3)

*Probado.* La equivalencia de la línea 55 vale en los dos sentidos. Hace falta admitir $G'$ vacío.

- Ida. Sea $G' = \{u - e_z : u \in G_Q^0,\ u_z \ge 1\}$. Es un ideal. Sea $v$ maximal en $G'$. Entonces $v + e_z$ es maximal en $G_Q^0$. Luego $v$ tiene grado $n - 4$.
- Vuelta. Es la prueba del Lema F, con cualquier $G'$ puro de serie $h'$.
- La identidad $h'_i = h_{i+1} - (i+2)$ da la fórmula de la línea 56.

*Comprobado* (`conjetura_f.py`). Mi buscador usa programación lineal entera (HiGHS). Un verificador aparte revisa cada ideal hallado: cierre, pureza y serie.

- Los cinco espacios de la nota: hallé $G_Q^0$ con $F$ en los cinco. También hallé $G'$ con serie $h'$. Verifiqué $F \cup (G' + e_z)$.
- 21 espacios extra sin punto bueno: todos pasan. Incluyen $\mathrm{PG}(2,3)$, $\mathrm{PG}(2,4)$, $\mathrm{AG}(2,4)$, STS(13) y STS(15). Incluyen también familias de dos y de tres rectas.
- 200 espacios al azar sin punto bueno, con $6 \le n \le 12$. Los 200 pasan. Dan 97 perfiles distintos.
- Recorrido de perfiles. Un perfil es $n$ con los tamaños $s_1 \ge s_2 \ge \dots$ de las rectas largas. Recorrí todo perfil que cumple estas condiciones necesarias de realización:
  - $3 \le s_\ell \le n - 1$, y $s_1 = n - 1$ solo con una recta larga;
  - $\sum_\ell \binom{s_\ell}{2} \le \binom{n}{2}$: cada par de puntos está en una sola recta;
  - $s_1 + s_2 \le n + 1$: dos rectas comparten a lo sumo un punto;
  - $\sum_{\ell \ge 2} \binom{s_\ell - 1}{2} \le \binom{n - s_1}{2}$: otra recta tiene $s_\ell - 1$ puntos fuera de la mayor, o más.

| $n$ | Perfiles | $h'$ O-sucesión pura | Casi lápiz ($h' = 0$) |
|---|---|---|---|
| 4 a 10 | 238 | 231 | 7 |
| 11 | 229 | 228 | 1 |
| 12 | 448 | 447 | 1 |
| 13 | 868 | 867 | 1 |
| 14 | 1675 | 1674 | 1 |
| 15 | 3223 | 3222 | 1 |
| 16 | 6154 | 6153 | 1 |
| 17 | 11670 | 11669 | 1 |
| Total | 24505 | 24491 | 14 |

Cada serie pura tiene un ideal hallado y verificado. Ningún perfil dio una serie no pura.

- Consecuencia. $h'$ depende solo del perfil. Luego la Conjetura F′ corregida vale para todo $Q$ con $n \le 17$. Es una comprobación exhaustiva con certificados. Usa la fórmula de la §1. No es una prueba para $n$ general.
- Controles: el de la nota (O5) y el no trivial de O5. El motor clasifica bien siete series conocidas: cuatro puras y tres no puras.

### 3.4 Punto 4: DS″ y Teorema S″ (§4, §5)

*Modelo propio.* Codifiqué DS″ en z3 desde la §4 y desde SEGMENTOS, §2. Un constructor arma la cuadrícula. Un verificador revisa las reglas de SEGMENTOS, §1, para todo $w \ge a$. Usa el criterio del cono. Dice que $\alpha w + \beta a \le 0$ vale para todo $w \ge a \ge 1$ si y solo si $\alpha \le 0$ y $\alpha + \beta \le 0$. Mi modelo reproduce el patrón de la línea 107 celda por celda.

*Probado.* Revisé cada paso de la prueba del Teorema S″. Son correctos. El conteo de la línea 80 da $\mathcal{M}$. Agrego dos precisiones: O7 y O10.

*Comprobado* (`teorema_s2.py`, `celda_sobre_banda.py`).

- Reglas locales. En cada tablero, z3 busca una solución de DS″ que rompa una regla. El vector queda libre: la consulta abarca todos. Hay una consulta por grupo: cota y bordes, monotonía horizontal, monotonía vertical y pureza. Cubrí los 96 tableros con $2 \le n \le 9$ y $2 \le m \le 13$. Las 384 consultas dan unsat.
- Multiconjunto. z3 busca una solución cuyo multiconjunto difiera de $\mathcal{M}$. De esos 96, recorrí los 56 con $n m \le 40$. z3 dio unsat en 54. Agotó 600 s en $9 \times 4$ y en $8 \times 5$. En los demás tableros lo comprueban las soluciones construidas. Cada una pasa por el control del multiconjunto.
- Controles negativos. Quité una condición de DS″ por vez. Nueve de diez dan una violación en un tablero chico. Mi verificador confirma cada una:
  - "$L_k$ termina en $S$": pureza de una $w$, en $3 \times 5$;
  - $s_k \ge 2$ con colgante: pureza de la $2a$ del colgante, en $3 \times 6$;
  - los modos: monotonía horizontal, en $4 \times 5$;
  - $(a, 0)$ al pie en el modo 2: monotonía horizontal, en $4 \times 5$;
  - $S$ al pie en el modo 1: monotonía horizontal, en $4 \times 5$;
  - $b_{p-1} = 0$ con $n$ par: cota y borde de la última columna, en $4 \times 5$;
  - el sumando $2 \sum_k b_k$ del conteo: multiconjunto, en $3 \times 5$;
  - la regla de enfrentamiento: monotonía horizontal, en $3 \times 5$;
  - la regla de la última columna: borde de la última columna, en $3 \times 5$.
- La décima condición es "ew excluye la banda del par $p - 1$". Quitarla no da violaciones en 11 tableros. Se sigue de las definiciones (O16).
- Unidades negadas. Negué una unidad pedida por vez. Las tres dan una falla de pureza en $5 \times 5$. Una es la columna $2k$ de una banda. Otra es la $2k + 1$ del modo 1. La tercera es la $n - 3$ con ew.
- Celda sobre la banda. Vale $0$ en los 77 tableros con $3 \le n \le 9$ y $3 \le m \le 13$ (O10). Sin $s_k \ge 2$ con colgante, z3 halla una $2a$ allí.
- Soluciones al azar. Pedí 4000 soluciones de DS″ con $C \ge 1$ y $V_3 \ge 1$. Cada pedido fija uno de nueve rasgos:
  - banda en el modo 1, 2 o 3: 440, 445 y 226 soluciones;
  - banda con colgante en su par: 397;
  - banda con $t_k = 1$: 445;
  - dos bandas: 352;
  - banda y arreglo ew: 144;
  - modo 2 con terna al pie de $L_{k+1}$: 134;
  - colgante en la columna libre: 55.
- Hubo 2638 soluciones, con $4 \le n \le 9$ y $4 \le m \le 13$. Los otros 1362 pedidos no tenían solución o agotaron 20 s. Las 2638 pasaron el verificador para todo $w \ge a$ y el control del multiconjunto. En cada una, la pureza usó cada unidad de $U$.

### 3.5 Punto 5: cobertura (§6)

*Familia del Lema H0 y exceso* (`ejemplos.py`). Probé los 13 vectores de REVISION_SEGMENTOS, §3.6, y $(9,11,0,22,0,1)$.

- DS′ no tiene solución en ninguno de los 14. DS″ tiene solución en los 14.
- Cada cuadrícula pasó el verificador para todo $w \ge a$, con su $U$.
- Las cinco filas de la tabla de la §6 son soluciones de DS″. Coinciden su $U$ y sus bandas.
- Menor $|U|$: 3 en once vectores y 5 en tres. Ninguno admite $U \subseteq \{n - 3\}$, como predice O12.

*Rangos* (`cobertura.py`, `resumen_cobertura.py`). La línea 135 deja estas cifras pendientes. Doy las que medí. Recorrí el modelo por punto con $C \ge 1$, $V_3 \ge 1$ y holgura $\le 1$. Probé DS′ primero y DS″ después. Para $n = 7$ recorrí $m \le 13$, no $m \le 15$. Para $n = 9$ tomé una muestra al azar.

| $n$ | $m$ | Vectores | DS′ resuelve | Piden DS″ | DS″ resuelve |
|---|---|---|---|---|---|
| 5 | $3 \le m \le 15$ | 4919 | 4918 | 1 | 1 |
| 7 | $3 \le m \le 13$ | 11843 | 11839 | 4 | 4 |
| 9 | $3 \le m \le 13$ | 1200 de 24.275, al azar | 1199 | 1 | 1 |

- Cada solución pasó el verificador para todo $w \ge a$, con su $U$. No hubo fallas ni errores.
- Ningún vector quedó sin solución de DS″. No hizo falta el buscador general.
- Piden DS″ seis vectores: $(5,11,0,10,0,5)$, $(7,11,0,14,0,7)$, $(7,13,0,17,1,7)$, $(7,11,1,15,0,5)$, $(7,13,0,18,0,6)$ y $(9,11,2,20,0,5)$.
- Los tres últimos no son de la familia del Lema H0 (O15).
- Los seis tienen menor $|U| = 3$ (`minimos_U.py`). Ninguno admite $U \subseteq \{n - 3\}$. Es forzoso por O12: piden más unidades que la del Lema 4.
- El modelo de DS′ de REVISION_SEGMENTOS confirma esos fallos de DS′ (`cruce_ds1.py`).

*Control cruzado.* Comparé DS′ con la corrida de REVISION_SEGMENTOS para $n = 5$ y $m \le 11$. Hay 1828 vectores comunes y ninguna discrepancia.

### 3.6 Punto 6: ideales 3D completos (`ideales3d.py`)

Cada ideal pasó cuatro controles: multiconjunto, cierre por divisores, pureza en grado $M - 3$ y serie. La serie esperada sale de las incidencias del espacio, sin la cuadrícula. Probé nueve pesos $(w, a)$: $(1,1)$, $(2,1)$, $(3,2)$, $(3,1)$, $(4,1)$, $(7,2)$, $(5,1)$, $(9,2)$ y $(10,3)$. Cinco cumplen $w > 3a$.

- $(5,11,0,10,0,5)$, espacio de SEGMENTOS, §10. $Q$ es uniforme: $G_Q^0$ es el símplice completo. La cuadrícula de DS″ es el patrón de la nota. $G_T^0$ evita $(0, 8, 0)$, pues $c' = 1$. Pasaron los nueve ideales. El mayor tiene 62.920 monomios.
- $(9,11,0,22,0,1)$, espacio de SEGMENTOS, §7. $Q$ es uniforme y $c' = 0$. La cuadrícula usa bandas en los pares 0, 1 y 2. Pasaron los nueve ideales. El mayor tiene 234.348 monomios.
- Diez espacios mixtos al azar, con $Q$ no uniforme y un punto bueno. Cada uno tiene una banda fuera del par $p - 1$. $G_Q^0$ sale del Lema F: $F \cup (G' + e_z)$. Pasaron 50 ideales, cinco pesos por espacio.
- Control negativo: un $G_Q^0$ con la serie de $Q$ sin una unidad pedida. Falla en los diez espacios. Aparece un maximal de grado bajo.

En total pasaron 68 ideales, con 1.053.179 monomios.

### 3.7 Punto 7: estilo (`estilo.py`)

El programa cuenta 203 frases. Dos superan 15 palabras: líneas 32 y 61. Las fórmulas cuentan como una palabra. Los problemas de términos están en O17.

## 4. Límites de la revisión

- No leí los programas de la instancia autora. No confirmo sus cifras: 699 puntos, 160 espacios y 109 perfiles. Repetí cada control con mis programas.
- Mi modelo de DS″ sale de mi lectura del texto. Donde el texto admite dos lecturas, elegí una. Tres hechos apoyan mi lectura. Reproduce el patrón de la línea 107. Realiza las cinco filas de la tabla. Su DS′ coincide con el de REVISION_SEGMENTOS.
- La búsqueda adversaria cubre tableros finitos. No prueba el Teorema S″. La prueba a mano sí lo cubre.
- La cobertura recorre $n = 5$ y $n = 7$ con holgura $\le 1$. Para $n = 9$ hay solo una muestra. No prueba que DS″ siempre tenga solución.
- El recorrido de perfiles usa la fórmula de la §1, que viene de D′. La comprobé en 700 espacios. No reprobé D′.
- Mi verificador pide un sucesor común a todo $w \ge a$. Es más exigente que la regla. No da falsos positivos.
- No revisé la §7 más allá de su coherencia con la §4.

## 5. Reproducción

Corré los comandos desde `revision_bandas/`. Usé Python 3.12, z3 5.4.1, SciPy 1.18.1 y NumPy 2.4.6. `lib_bandas.py` es la biblioteca común. Los cómputos pesados corrieron en la cola de la Mac.

| Comando | Punto | Salida |
|---|---|---|
| `python3 unidades_formula.py 700 13 5` | 1 | `unidades_formula.log` |
| `python3 lema_f.py 900 12 7 200` | 2 | `lema_f.log` |
| `python3 conjetura_f.py clasicos` | 3 | `conjetura_clasicos.log` |
| `python3 conjetura_f.py azar 200 11` | 3 | `conjetura_azar.log` |
| `python3 conjetura_f.py perfiles 4 14` | 3 | `conjetura_perfiles.log` |
| `python3 conjetura_f.py perfiles 15 17` | 3 | `conjetura_perfiles_15_17.log` |
| `python3 conjetura_f.py control` | 1, 3 | `conjetura_control.log` |
| `python3 teorema_s2.py 9000 9 13 40` | 4 | `teorema_s2.log` |
| `python3 teorema_s2.py 4000 9 13 40 23`: partes 2 y 3 | 4 | `teorema_s2_controles.log` |
| `python3 celda_sobre_banda.py 9 13` | 4 | `celda_sobre_banda.log` |
| `python3 ejemplos.py 5000` | 5 | `ejemplos.log`, `ejemplos.jsonl` |
| `python3 cobertura.py 14000 5 3 15 1 0 1 0 1 cob_n5_m15_h1.jsonl` | 5 | `cob_n5_m15_h1.log`, `.jsonl` |
| `python3 cobertura.py 14000 7 3 13 1 0 1 P 3 cob_n7_m13_h1_pP.jsonl`, con P = 0, 1, 2 | 5 | `cob_n7_m13_h1_p*.log`, `.jsonl` |
| `python3 cobertura.py 9000 9 3 13 1 1200 9 0 1 cob_n9_m13_h1_muestra.jsonl` | 5 | `cob_n9_m13_h1_muestra.log`, `.jsonl` |
| `python3 resumen_cobertura.py` | 5 | `resumen_cobertura.log` |
| `python3 minimos_U.py` | 5 | `minimos_U.log` |
| `python3 cruce_ds1.py` | 5 | `cruce_ds1.log` |
| `python3 ideales3d.py 7000 10 3` | 6 | `ideales3d.log` |
| `python3 estilo.py ../BANDAS.md` | 7 | `estilo.log` |

Las partes 2 y 3 de `teorema_s2.py` corrieron dos veces. Dan los mismos tipos de violación y las mismas cifras. Cambian solo las cuadrículas de ejemplo.
