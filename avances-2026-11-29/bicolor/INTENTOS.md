# Intentos: terminación del D′ bicolor `OE`

## 1. Reproducción (05:13–05:20 UTC)

- Escribí `dbic.py`: D′ bicolor propio, en filas unitarias, con registro por ronda.
- `h_dual` calcula $h(N^*)$ por otra vía: suma sobre soportes de rango 3, con oráculo de rango, y $T_N(1,y)$.
- `verificar` arma el ideal de la pila y controla cierre, pureza y función de Hilbert.
- La pila sale de `arena.py` del autor (Teorema P″). El D′ y el verificador son propios.
- Catálogo de 4 a 9 puntos: 4.546 instancias, 5.856 pares (geometría, $L_0$). Probé toda $L_0$ admisible, no sólo una.
- Resultado: 5.856 de 5.856 pilas verificadas. Nunca más de $u_0$ cadenas impares. Siempre $n_E\le b_E$.
- La cola de la Mac tenía trabajos esperando desde hace dos horas. Corrí todo directo, en tramos de menos de 3 minutos.

## 2. Instrumentación (05:20)

- `stats.py` mide por ronda: demanda ponderada pendiente $D$, área libre $F$, $W=D+\text{holgura}-F$, $Y=F-\text{área mínima}(m)$, pares (reserva, fila libre mayor), filas sobrantes.
- Unidades: filas unitarias. La holgura vale $b_O+2b_E=2S$ (identidad de área controlada con `assert` en cada corrida).
- Catálogo: el descenso de necesidades nunca falla. El proceso par empieza sin $2J_E+2$ filas de longitud $x$ en 26 de 4.293 corridas.

## 3. Búsqueda dirigida: arcos maximales (05:24)

- Idea: la cota de cadenas impares (F4) debería caer cuando todas las rectas impares tienen la masa máxima y $x$ es grande.
- Familia: arco maximal de Denniston de grado $n'$ en $\mathrm{PG}(2,2^h)$. Toda recta lo corta en 0 o $n'$ puntos. $L_0$ sobre una recta exterior.
- `arcos.py`: (F4) falla en 321 perfiles con $q\le32$. El menor: $q=8$, $n'=4$, $u_0=9$, $a_0=0$, $x=28$, $K=9$: 11 cadenas impares.
- `denniston8.py` arma el espacio real (dual de un hiperóvalo de $\mathrm{PG}(2,8)$) y confirma el perfil: 64 rectas de masa 9.
- Sorpresa: `arena.py` arma igual la pila y el verificador la acepta. (B3) es suficiente, no necesaria.
- Conclusión: la Conjetura B, tal como está escrita (produce un sistema bicolor), es falsa. La pila igual existe.

## 4. Arena con la regla nueva (05:28)

- (B3) acota los bolsillos impares por $\epsilon x+D_O$: cada impar muerto deja un bolsillo impar.
- Idea: poner las cadenas impares al final, ordenadas para que la de la derecha muera primero.
  Así cada impar muerto cae en el último bolsillo. Quitar 2 de un bolsillo par o del último no crea bolsillos impares.
- Da la condición (B3*): $\#\{s:A_s\text{ impar}\}\le b_O$. Vale siempre que $b_O\ge x$.
- `b3star.py`: (B3*) vale en las 5.856 corridas del catálogo, 200 al azar y los 2.410 perfiles de arcos. (B3) falla en 321 arcos.

## 5. (F6) literal (05:33)

- Medí $S+p-W-Y$ en cada ronda del proceso par. Es negativa en corridas que terminan bien (`f6literal.py`).
- Catálogo: 4 corridas con $Y$ por pares; al azar 21 de 200; arcos 73 de 464. Peor caso: $-1059/4$.
- Entonces (F6) no es un invariante. Sólo sirve en el estado hipotético sin filas, como en el Lema 2 de `INF`.

## 6. Descenso (05:34)

- Lema 3 de `INF` en filas unitarias: probado para el proceso impar (corre primero, cobra $x$ en la ronda 1).
- Para el proceso par hace falta que el nivel cobre $x$ alguna vez. Falla esa hipótesis en 162 de 442 arcos y 2 de 166 al azar.
  El descenso igual vale en todos.

## 7. Caso $u_0=1$ (05:35, tras el mensaje del coordinador)

- `dos-capas` 14.4 y 14.5 ya tienen la holgura exacta $E_1=b_E$ y una cota con cobro $J_E(J_O+1)$.
- Aporte propio: el cobro por agujero es $\le J_E$ (antes de $T$ sólo cobran salidas pares). Da $J_OJ_E$.
- Aporte propio: $n_E\le\max(\lfloor x/2\rfloor,1)\le x<b_E$ y (B4) salen siempre. Cierra el teorema para $u_0=1$ bajo la hipótesis.
- `perforado.py`: las cadenas pares de `OE` coinciden con D′ fino sobre el tablero perforado en 1.123 de 1.123 corridas con $u_0=1$.
- La hipótesis cubre las 1.038 corridas del catálogo con $u_0=1$. Falla en $\mathrm{AG}(2,7)$ menos una recta ($61>49$).

## 8. Cargos reales con $u_0=1$ (05:42)

- `cargos.py` corre D′ fino sobre el tablero perforado y reparte los cargos como en el Lema 2 de `INF`.
- En $\mathrm{AG}(2,q)$ menos una recta: incrementos 8, 19, 25 para $q=7,11,13$; cargos a agujeros 11, 21, 33.
- Las cotas probadas dan 15/30, 32/90, 43/132. El cobro $J_OJ_E$ es la parte gruesa.
- Probé las fórmulas $2J_O$ y $J_O+J_E$ para el cobro total de agujeros: ninguna vale en los tres casos. No sigo.
- Con pares pendientes al final de una corrida normal el cobro por agujero supera $J_E$: no es un estado sin filas, no contradice la prueba.

## 9. Búsqueda de una falla de filas (05:45)

- `arco8_azar.py`: subestructuras reales del contraejemplo de $\mathrm{PG}(2,8)$ (parte del arco, parte de $L_0$, unidades al azar).
  3.300 instancias: `OE` nunca se queda sin filas; (B3) falla en 27; (B3*) nunca; 1.966 pilas verificadas, el resto armadas.
- `arco16_azar.py`: lo mismo con arcos de Denniston de grado 4 y 8 en $\mathrm{PG}(2,16)$.
  Grado 4: 800 instancias, (B3) falla en 3. Grado 8 denso (90 a 120 puntos del arco): 300, (B3) falla en 41.
  Nunca faltan filas. (B3*) nunca falla. No hallé contraejemplo a la terminación.
