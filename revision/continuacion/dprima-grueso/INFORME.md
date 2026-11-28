# Revisión adversaria: D′ grueso

Material: `avances-2026-11-28/dprima-grueso/RESULTADO.md`, secciones 2 a 7 y la sección 9 nueva.
Fecha: 28 de noviembre de 2026.
Todos los programas de esta carpeta son propios. Sólo `g0brev.py` lee el D′ del autor, como caja negra.
Las rutas son relativas a esta carpeta.

## 1. Veredictos

| Resultado | Veredicto |
|---|---|
| Lema B (balance) | probado |
| Proposición 3.1 | probado |
| Refutación de la Conjetura 10.4 | probado (falso el enunciado de 10.4; contraejemplos reproducidos) |
| Proposición 4.1 | probado |
| Conjetura M↑ | no probado (conjetura; sin contraejemplo) |
| Lema P | probado |
| Teorema F6 | probado |
| Condición (C) de F6 | no necesaria en todo lo probado (obs. 11) |
| Corolario F6.1 | probado salvo detalles (obs. 13: novedad sólo desde $q=9$; corregido) |
| Lema N | probado salvo detalles (obs. 15; corregido) |
| Conjetura G0 | no probado (conjetura; sin contraejemplo) |
| Teorema 9.1 | probado como criterio; su condición se calcula caso por caso (obs. 17 a 19) |
| Desigualdades D1 a D5 | probado |
| Análogos gruesos de (2) falsos | probado (testigo reproducido) |

No hallé ningún contraejemplo dentro de las hipótesis de un resultado probado.

## 2. Observaciones

### Lema B y presupuestos

1. **Lema B.** Rehíce la prueba. (7.1) determina $y_{c-1},\dots,y_1$ desde arriba. Una unidad en $x_c$ los cambia en $-1,+1,\dots$.
   El cambio de $\sum i\,y_i$ es $-\lceil (c-1)/2\rceil$ en las dos paridades. $x_1$ no aparece. Correcto.
   Control (`lemaB.py`, `lemaB.log`): 20.000 sistemas al azar resueltos con signo libre, 0 fallas.
   También 150 PVE propias verificadas contra $h$, 0 fallas.
2. **Proposición 3.1.** Rehíce la cuenta. Con $H=2g+1$: $2T=\binom n2-\binom K2-g-\sigma$ y $2A_T=\binom n2-\binom K2-K-g$.
   Así $T-A_T=(K-\sigma)/2$. Con $H$ par: $T-A_T=K-\sigma/2$, y los finos aportan $\lfloor (K+1)/2\rfloor+\lfloor K/2\rfloor=K$. Correcto.
3. **Proposición 4.1.** Correcta. Control: 191 perfiles por regla, fórmulas de M y M↑ sin fallas (`lemaB.log`).

### Refutación de la Conjetura 10.4

4. Reconstruí los tres espacios desde `catalog3_9.pkl` (`contra.py`, `contra.log`). Coinciden rectas, dobles, $n=13$, $K=4$, $b'$ y $\sigma$ de la tabla.
   $h$ por dos métodos propios (subconjuntos generadores y enumeración de elementos): iguales, y iguales a `contra_M.log`.
5. La regla M, patrón $(2,2,2,2,1)$, es infactible con dos buscadores exactos propios: programa entero y profundidad exhaustiva.
6. Recorrí los 55 patrones con ambos buscadores. Acuerdo total. Factibles: 53, 51 y 52. Toda pila hallada pasó cierre, pureza y $h$.
   $(1,1,1,1,1,2,2)$ y M↑ $(1,2,2,2,2)$ sirven en los tres. Con gruesos al fondo sirven $g=1,2,3$.
   Nota: `filas.py` del autor halló menos patrones (27, 17, 14). Es más débil, como dice la sección 5.
7. Conteos del catálogo con perfiles propios (`catalogo.py`, `catalogo.log`): 3.391 perfiles con $b'<0$.
   Hay 3 con $H$ impar y $\sigma>K$ (los de la tabla), 0 con $H$ par y $\sigma>2K$, y 1.108 con $H$ par y $\sigma=0$.
   $\sigma$ geométrico coincidió con el numérico en todas las instancias.

### Lema P

8. Correcto. El corte $P'_j$ usa $P_j$, que es corte interno porque $j<\ell(\lambda^{(s+1)})\le\ell(\lambda^{(s)})$.
   La cuenta $P_j-P'_j\le\tau_{s+1}$ usa la inclusión parte a parte. El lema no da (7.1); el texto lo dice.

### Teorema F6

9. **Prueba.** La revisé paso a paso. Tipos de rectas, (6.1), (6.2), capacidades y paridades valen.
   El Lema Z se aplica bien: los cortes del piso $j+1$ antes de $B_{j+1}$ son pares, y $B_{j+1}\ge 4f_j-2$.
   El caso $R_j=s_j=0$ con $a_0=0$ pide $u_0\ge2$. Vale, porque $|L_0|\ge2$.
   La afirmación «(C) vale si $a_0\ge2$» es correcta: $a_0x\le\lambda_4+2\lambda_6$.
10. **Control propio** (`f6rev.py`, `parabolas.py`, `f6azar.py`). Construcción reescrita desde el texto, verificación contra $h$.
    - Parábolas en $\mathrm{AG}(2,q)$, $q=7,8,9,11,13$, todo $u_0$ y dos elecciones de unidades: 78 ideales, 78 correctos (`parabolas.log`).
      $q=8$ y $q=9$ usan cuerpos propios $\mathrm{GF}(8)$ y $\mathrm{GF}(9)$.
    - Espacios abstractos con la forma de F6: 4.000 casos, 4.000 correctos (`f6azar_abs.log`).
    - Subconjuntos de $\mathrm{AG}(2,q)$, $q=5,7,8,9$, más direcciones: 3.000, 3.000 correctos (`f6azar_ag.log`).
    No hallé ninguna falla dentro de las hipótesis.
11. **¿Es necesaria (C)?** No en lo probado. El voraz no falló en ningún caso sin (C):
    - 636 del modo abstracto, 150 del modo afín y 4.000 dirigidos sin (C) (`f6azar_sinC.log`), todos verificados contra $h$.
    - Parábolas con $a_0=1$ (fuera de (C)): voraz correcto para $q=7,\dots,13$.
    - Dominio numérico del voraz (`c_numerico.py`, `c_numerico2.py`): $x\le30$, $a_0\le8$, $u_0\le14$, 18.913.959 tuplas.
      Sólo fallan cuatro tuplas, todas con $\lambda_4=0$ y $F=1$. Ninguna es realizable.
      En $(2,1,3,3,1)$ los pares $(p,y)$ darían $2\#\{p,y,y'\}=3$. En las otras tres, un punto de $X$ necesitaría más secantes que unidades.
    Conclusión: (C) parece removible. Falta una prueba; sugiero agregar la cota por punto (cada $y$ está en $\le u_0$ secantes) al paso 5.

### Corolario F6.1

12. **Prueba.** Correcta para $q$ impar. Revisé $b'=-\binom q2+q-a_0(q+1)/2$ contra el cómputo. Coincide.
13. **Novedad: detalle.** Con $q=7$ no es nueva. `continuacion-ponderada/local/SEIS_EXTERIORES_COMUNES.md` y `OCHO_EXTERIORES_COMUNES.md`
    cubren una recta con pesos libres y hasta siete u ocho puntos de peso común fuera. La parábola tiene $q$ dobles fuera de $L_0$.
    Lo mismo vale para toda instancia de F6 con $x\le8$, incluidas todas las del catálogo de 9 puntos.
    Para $q\ge9$ no hallé cobertura. Revisé C1 a C6, U, U4, D, D6, 10.1, 10.1′, `UMBRAL_EN_LA_RECTA.md`
    (pide $a_0\ge1+\binom{q-1}2$), `MASA_SEIS_COMPLETA.md` y `FONDO_LIBRE_Y_MASA_SEIS.md` (fallan por $L_0$ o por las secantes de masa cinco).
    No revisé uno por uno todos los archivos de `continuacion-ponderada`. Corregido en RESULTADO.md («Corrección de la revisión»).
14. **Arcos generales.** «Las pendientes no secantes deben ser dobles» es sólo para el Lema N, no para F6.
    Con $q$ par el Lema N falla: la pendiente del núcleo tiene un solo grupo de peso $\ge4$. Mi control lo confirma ($q=8$). Corregido.

### Lema N

15. El argumento de la última clase insertada es correcto: (b) acota los no designados por $a_{j-1}+1\le3$.
    Detalles corregidos: la base 3 se excluye porque $x$ sólo tiene grupos de peso $\le2$.
    U con $t\le1$ no se prueba con el Teorema I. Igual queda excluido: la hipótesis contradice U, U4, D y D6 de modo directo.

### Conjeturas M↑ y G0

16. Control propio (`marriba.py`). Programa entero propio, verificación contra $h$.
    - Muestra del catálogo: 400 perfiles con $b'<0$ para M↑ y 400 con $H$ par y $\sigma=0$ para G0. 800 de 800 correctos (`marriba_cat.log`).
    - Al azar: 3.000 espacios de 10 a 14 puntos, pesos $\{1,2\}$, $b'<0$, $n\le28$.
      Mitad subconjuntos de $\mathrm{PG}(2,q)$, $q\in\{3,4,5,7,8,9\}$; mitad espacios abstractos no necesariamente representables.
      M↑: 3.000 de 3.000 pilas verificadas contra $h$ de la geometría. De ellos, 656 son casos de G0: 656 de 656 (`marriba_azar.log`).
    Sin infactibles ni tiempos agotados. Las conjeturas siguen en pie. No están probadas.

### Sección 9: Teorema 9.1

17. **Qué es teorema y qué es cálculo.** Es teorema: si $\sum_j\min(r_j,r_{j-1},u_0)\ge E$, la lista dada es una PVE que realiza $H_N$.
    Es cálculo caso por caso: los $r_j$ salen de correr D′ en $S'$ con las reglas de orden. La desigualdad se comprueba en cada caso.
    No hay prueba de que el criterio valga siempre. RESULTADO.md lo dice («Probado como criterio»).
18. **Prueba.** La revisé línea por línea. Es correcta.
    - Las reglas de orden son legítimas: la sección 4 del informe permite orden inicial libre y quitar cualquier unidad suelta.
    - El conteo: en $S'$ simple la pila fina tiene $t_1=\#$rectas secundarias (informe, sección 4). Así los doses dilatados igualan las rectas sin unidades más las $E$ secantes.
    - El anidamiento usa sólo la regla de ventanas de la pila fina. Vale para **cualquier** PVE fina de $S'$, no sólo para D′.
    Detalle de redacción: si $T_j=0$, $2T_j$ no es corte. El caso cae en «cola de huecos $\le3$». No cambia nada.
19. **Ataque** (`g0brev.py`). Hipótesis, $E$, pisos gruesos e ideal propios. Pisos finos de dos fuentes.
    - D′ del autor: 6.000 casos al azar (afín general y afín con rectas largas, $q=4,5,7,8,9$, $n\le46$). Criterio válido en 6.000. 6.000 ideales correctos.
      En 400 casos más medí la holgura $\sum_j\min(\cdot)-E$. Mínimo 1. Nunca cero ni negativa.
    - PVE fina cualquiera de $S'$, hallada por el programa entero propio: criterio válido en 4.396 de 6.000. Todos esos ideales correctos.
      En los 1.604 restantes las colas no alcanzan. El criterio depende de la pila fina elegida. Las reglas de orden de D′ importan.
    No hallé un caso dentro de las hipótesis donde las colas de D′ no alcancen.

### Sección 9: desigualdades

20. **D1 a D5.** Las pruebas son correctas.
    D2: el exceso de una clase de peso $a\le2$ en $v$ rectas es $a(v-1)\le2\binom v2$, y $\sum\binom v2\le\binom B2$.
    D3: $\lceil m/2\rceil\le(m+1)/2$ y la entereza del lado izquierdo. También vale «$R^T_i$ cuenta partes de tamaño $\ge i+1$».
    D4 es De Bruijn y Erdős. D5: las rectas $pq$ son distintas entre sí y de $L_1$.
    Control (`desrev.py`, `desrev_azar.log`): 20.000 espacios de 10 a 14 puntos, pesos $\{1,2\}$. 0 fallas en D1 a D5.
21. **Análogos falsos.** Reproduje el testigo: índice 379, punto 8 doble, $n=10$, $K=6$. Fallan $(2\mathrm{T})$ y $\Lambda_3\ge h$ (`desrev_testigo.log`).
    En mis 20.000 espacios al azar no fallaron. El testigo es chico y especial.

## 3. Programas

| Archivo | Contenido |
|---|---|
| `geo.py` | cuerpos finitos, PG(2,q), espacios al azar, $h$ de $N^*$ por dos métodos |
| `pve.py` | ideal de una PVE, verificador (cierre, pureza, $h$), programa entero y búsqueda exhaustiva |
| `contra.py`, `contra.log` | tarea 2 |
| `lemaB.py`, `lemaB.log` | tarea 3 |
| `f6rev.py`, `parabolas.py`, `f6azar.py`, `c_numerico.py`, `c_numerico2.py` y sus `.log` | tarea 4 |
| `catalogo.py`, `catalogo.log`, `perfiles_rev.json` | conteos del catálogo |
| `marriba.py`, `marriba_*.log` | tarea 6 |
| `g0brev.py`, `g0brev_*.log` | Teorema 9.1 |
| `desrev.py`, `desrev_*.log` | D1 a D5 y testigo |

El cómputo pesado pasó por la cola de la Mac. No modifiqué programas del autor.
Cambios en RESULTADO.md: cuatro párrafos marcados «Corrección de la revisión» (obs. 13, 14 y 15).
