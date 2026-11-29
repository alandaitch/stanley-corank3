# Revisión independiente, PARTE II de RESULTADO_congelado.md (secciones 9 a 12)

Fecha: 29 de noviembre de 2026. Revisor: IA, con código propio (`p2_*.py`).
Leí las secciones 0 a 8 para la notación. Leí las secciones 1 a 4 de `C27` (Lema 1, D′, Lemas 2 y 3, sección 4).
No usé el código del autor para ningún veredicto. Solo leí `mixto.py` para comparar convenciones.

## Tabla de veredictos

| Enunciado | Veredicto | Control propio |
|---|---|---|
| Lema 13 ($H_{N(a)}=y^aH_Q+[a]_yH_P$) | probado | identidad comprobada, catálogo 4 a 9 completo y 10 al 16 % (8.478 pares), $a\in\{1,2,4\}$ |
| Lema 14 (pegado) | probado | (G1)+(G2) predicen el éxito del pegado en todos los casos probados (p2_test5) |
| Lema 15 ($B_j$) | probado | serie de $B_j$ igual a $H_P$ en todos los casos |
| Lema 16 (primera cadena de D′ al final) | probado | D′ propio: primera cadena $=\min(k_Q,R_i)$ y última parte $=\lambda_s$, sin excepción |
| Teorema 17 | probado (depende del Teorema A de `C27`) | 6.000 T-torres al azar con (D) y (E): pegado verificado contra $h$ en todas |
| Torre mixta (M1), (M2), (M3) | probado | `es_T_torre` y (D), (E) en todas las torres construidas |
| Corolario 18 | probado | catálogo 4 a 10: casos con (♣), ideal verificado |
| Corolario 19 | probado | catálogo 4 a 10: casos con (♠), ideal verificado |
| Corolario 20 | probado (el caso $Q$ colineal sale del Teorema 1, ver D1) | $H=2$: pared de unidades verificada (p2_test6); $H=3$: vía 18 o 19; $Q$ colineal: p2_test10 |
| Cómputo: todo par hasta 10 puntos cumple 18, 19 o 20 | confirmado | **todos** los 52.489 pares de 10 puntos, más 4 a 9 completos |
| Lema 21 | probado | catálogo 5 a 9 completo, 10 al 1 %, PG(2,5) y PG(2,7): 62.635 rectas finales con (a) y (b); D′ termina, cadena y pila correctas |
| Corolario 22 | probado | 62.568 casos con $L_0$ exterior (48.140 con $L_0$ no máxima); pegado verificado |
| Lema 23 | probado (hereda los Lemas 6 a 8 y la Proposición 9) | 127.450 tableros al azar cerca del borde de (N4): D′ termina, cadenas válidas |
| Teorema 24 | probado | 261 espacios (subconjuntos de PG(2,5), PG(2,7), PG(2,11), AG(2,5)+p) con (R2) y (R3): ideal verificado |
| Lema 25 | probado salvo detalles de redacción (D3) | 45.057 tableros al azar con $q_1=0$ o (N4′); 3.281 fuera de (N4) |
| Teorema 26 | probado | catálogo 4 a 9 completo: 4.061 ternas con (B′), 48 de ellas sin (B); pila verificada contra $h$ |
| Corolario 27 | probado (sin ejemplo propio donde aporte) | ver D4 |

Ningún enunciado de la Parte II resultó falso. No encontré un hueco.
Los veredictos "probado" heredan la Parte I (Lemas 4 a 9, Proposición 9, Teorema 1) y `C27` (Teorema A, Lema 1, sección 4).
Leí esas pruebas en la medida en que la Parte II las usa. No las revisé de forma exhaustiva.

## Lectura de las pruebas: puntos controlados

**Lema 13.** Recalculé el numerador. Los rayos de un punto aportan sólo en grado $n-1$. El punto $p$ aporta $(t-1)(y^W-y^n)$. Coincide.

**Lema 14.** Cierre: bajar $x$ desde $x=a$ cae en $C\subseteq B$. Pureza: $(a-1,y,z)$ es maximal si y sólo si $(y,z)$ es maximal en $B$ y no está en $C$. Con (G2) su grado es $n-3$. Correcto.
La frase "$H_P$ tiene grado $W-2$" sólo necesita "a lo sumo $W-2$". Es lo que se usa.

**Lema 15.** Recalculé la serie columna por columna. Las alturas no crecen por $j_{s+1}\ge j_s-1$. Correcto.

**Lema 16.** Primera ronda: $p=J_Q\le K-2$ da $f_p=k_Q$ y todas las ofertas valen $k_Q$. El prefijo son los niveles con $R_i\ge k_Q$. Las salidas tienen etiqueta $R_i$ y forman parte de la misma cadena. Luego $c_i=\min(k_Q,R_i)$.
Sección 4 de `C27`: con el ladrillo al final, siempre es el último afectado. Las unidades nuevas $(w-1,1)$ caen antes. Correcto.
Probé el orden inicial de los otros ladrillos y la unidad quitada al azar: la última parte no cambia.

**Teorema 17.** La cara de $\Gamma_Q$ en la columna $s-1$ tiene altura $W-s-\mu_s$. (G1) pide $\mu_s\ge j_s$. (G2) pide $\mu_s\le j_s$ en las esquinas defectuosas. Con (E) vale $\mu_s=\lambda_s=j_s$, porque $\lambda_s\ge2$. Correcto.
Control: (D) y (E) son suficientes, no necesarias. Hubo 390 torres sin (D)+(E) que igual cumplen (G1)+(G2) y pegan bien.
Cuando fallan (G1) o (G2), el pegado falla (pureza o cierre). Las hipótesis del Lema 14 no son superfluas.

**Torre mixta.** (M1): el multiconjunto coincide nivel por nivel. $z_u$ decrece estrictamente mientras es positivo, luego las bajadas son de a uno. (M2) y (M3) correctos, incluido el empate en $\min(g,\theta)$.

**Corolarios 18 y 19.** $R_i=z_{i+1}+E_i$ (o la fórmula con $g_f$ y $E'_i$). En la parte alta $\lambda_s=j_s$. En la parte baja, (M3) y la primera opción de (♣)/(♠) dan $c_{c-1}\ge s$. La cota $k-z_\theta\ge0$ usa (H1). Correcto.

**Lema 21.** Comentario menor: con $K=J_Q+1$ también valen $k_Q$ todas las ofertas, porque $f_{J_Q}=f_{K-1}=k_Q$. La división de casos del autor sigue siendo correcta: la hipótesis (b) se usa para las dos partes por piso, y ahí $K=J_Q+1$ sí necesita $R_{J_Q}<k_Q$.
La cuenta de "dos partes" es correcta: un piso de una parte obliga a una etiqueta de nivel $K-1$ mayor o igual que $s\ge k_Q-(J_Q+1-K)$.

**Lema 23.** Rehice la cuenta de (N3): en $c=v-1$ la diferencia es $iv(v-1)/2\ge0$. Luego $c\le v-2$ y hubo a lo sumo $v-1\le\beta_{i-1}-1$ bajas. Correcto.

**Teorema 24.** Controlé cada paso: holgura $b=e+t'$ tras quitar $C_0$ (área y demanda ponderada bajan lo mismo), diferencias $\nu_q-\nu_{q+1}=\beta_q-y$, (N2) con $K\ge h+1$, (N3) en los tres rangos, ladrillos menores que $K$, $\lambda_s\ge q+1\ge2$ en todos los pisos.
El código comprueba la holgura y la monotonía de las demandas en cada caso. No hubo diferencias.

**Lema 25.** El reparto de cargos es correcto: un objeto de la primera ronda recibe a lo sumo $q_1-p'$ cargos antes de $A$ y $p'$ desde $A$, contando los pares finales.

## Detalles pendientes

**D1. Corolario 20 y Parte II con $Q$ colineal.** El texto remite a "el caso es conocido" sin referencia. El hueco se cierra con el Teorema 1: tomar $L$ un rayo de un punto, torre nula y pared de una parte $\omega_s=(W-s)$. Cumple (P1), (P2) y (P3), con $b_\mu=1$ para $2\le\mu\le W-1$. Verificado con `p2_test10.py` para $W\le8$, $a\in\{1,2,3,5\}$. Sugerencia: escribir esa línea en el texto.

**D2. Sección 12, frase de `control_corolarios.py`.** Dice "o tienen $H\le2$ (Corolario 20)". El Corolario 20 cubre $H\le3$. Con $H=3$, (♣) o (♠) son vacías, así que la frase es correcta pero confusa.

**D3. Lema 25, redacción.** "Hay $J-q_1$ reservas de la primera ronda" debe decir "a lo sumo": una salida con resto cero no retira fila. No cambia la cuenta.

**D4. Corolario 27.** La prueba es correcta: repite la del Teorema 24 con el Lema 25 en lugar del Lema 23.
No hallé ningún caso donde falle (R3) y valga la condición del Corolario 27. Busqué en el catálogo, en subconjuntos de PG(2,q) con $q\in\{5,7,11\}$ (incluida una familia con una exterior larga, `p2_test9.py`) y en los perfiles $TD(q,q)$, $q\le13$.
En los $TD(q,q)$ el resto tiene $q_1^\circ=J$: todos los niveles son pesados y la condición del Corolario 27 falla donde falla (R3).
El enunciado no promete casos nuevos, así que no es un error. Sin ejemplo, su utilidad queda sin mostrar.

**D5. Dependencias.** Los veredictos dependen de la Parte I (Lemas 5 a 9, Proposición 9, Lema 4, Teorema 1) y del Teorema A de `C27`.
Para la Parte II, mi código propio reproduce D′ y la sección 4 de `C27` y verifica cada ideal contra $h$ por bases. Eso cubre esas dependencias en los casos probados, no en general.

## Método de verificación

- $h(N(a)^*)$ por **actividad externa de bases** de $N(a)$: $h_i=\#\{B:\mathrm{ext}(B)=n-3-i\}$. Es otra vía que el conteo de generadores del autor.
- Cada ideal: cierre, pureza en grado $n-3$ y conteo por grado igual a $h$.
- D′ y la pila de la sección 4 de `C27` escritos desde el texto, con orden inicial y unidad quitada al azar.
- Pesos probados: $a\in\{1,2,3,4,5\}$ según el programa.

## Programas (en esta carpeta)

- `p2_core.py`: geometría, $h$ por bases, D′, pila de `C27` §4, ideales, verificador, torre mixta, $B_j$, pegado.
- `p2_test1.py`: Lemas 13, 15, 16, Teorema 17 y Corolarios 18 a 20 en el catálogo; cobertura de 18/19/20. Registros de 10 puntos: `p2_test1_m10.log`, `p2_test1_m10b.log`.
- `p2_test2.py`: Lema 21, Corolario 22, Teorema 24 y Corolario 27 en el catálogo.
- `p2_test3.py`: Lemas 23 y 25 con tableros al azar cerca del borde. Registro: `p2_test3_big.log`.
- `p2_test4.py`: subconjuntos de PG(2,q): Teorema 24, Corolario 27, Corolario 22. Registro: `p2_test4_q7.log`.
- `p2_test5.py`: Teorema 17 con T-torres al azar; contraste (D)(E) contra (G1)(G2).
- `p2_test6.py`: Corolario 20 con $H=2$ (pared de unidades).
- `p2_test7.py`: Teorema 26 en el catálogo.
- `p2_test8.py`: AG(2,q) más un punto: búsqueda de casos del Corolario 27.
- `p2_test9.py`: PG(2,q) con un rayo entero y una exterior larga: búsqueda de casos del Corolario 27.
- `p2_test10.py`: $Q$ colineal, tablero de una parte por piso (D1).

Ningún proceso queda corriendo. La corrida de `p2_test8.py` con $q=7$ se canceló en la cola, sin resultado.
