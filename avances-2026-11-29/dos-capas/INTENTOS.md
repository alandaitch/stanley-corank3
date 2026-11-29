# Intentos de la ruta de dos capas

Fecha: 29 de noviembre de 2026. Las abreviaturas son las de `RESULTADO.md`.
Cada intento dice qué se probó, por qué no cerró y qué registro lo muestra.

## 1. Dos capas literal: D′ dilatado de los dobles arriba y perfil real abajo

- Idea: los pisos finos borran las unidades exteriores con las partes de la pila real. Arriba va una pila de $N_0$.
- Falla 1: el perfil real puede no anidar. Grilla $2\times3$ con dos unidades (`grilla.py`). Prueba a mano en `RESULTADO.md`, sección 10.
- Falla 2: con perfil real fijado, los ladrillos con nacimientos existen sólo en 248 de 423 perfiles (`exp6.py`).
- Causa: la capa fina no tiene holgura cuando las rectas por unidades llevan dobles (Proposición DC1).

## 2. La pared

- Un bloque fino de tamaño $m\ge4$ en el último piso fino pide encima una parte gruesa de tamaño $\ge m-2$.
- Con una unidad exterior $z$ y perfil real, el primer piso grueso debe dominar el haz de $z$.
- D′ no lo da. En $\mathrm{AG}(2,q)$ el haz de un punto del infinito pide $q$ ladrillos de tamaño $q-1$. D′ da dos (`control_afin.py`).
- Intenté fijar cadenas de haz antes de D′, como el Algoritmo H de `MA`. El cobro a las reservas crece con el cuadrado de las etiquetas fijadas.
  No hallé un cobro mejor. Queda abierto. Es el problema 2 de `RESULTADO.md`, sección 12.

## 3. Pegado por otro eje

- Idea: apilar la capa fina en la coordenada $x$ o $y$ de la pila gruesa (regla (15) de `INF`).
- Resultado: la condición es un corte del piso fino en cada ventana $[W_j-p_j,W_j]$. $p_j$ es la última parte del piso grueso $j$.
- Da lo mismo que los Teoremas 10.1 y 10.1′ de `PU`: un grupo designado y grupos chicos. No cubre dos rectas largas por una unidad.

## 4. Cadenas sin nacimientos sobre el tablero de $(n,K)$

- Idea: una pila fina de $H$ capas con capas ocultas (Lema A) y cadenas de D′ con pagos modificados.
- Falla: no existen en 9 de 341 perfiles DC y 12 de 341 INV (`exp7.py`). Ejemplo: $n=9$, $K=4$, masas $5,5,4,4,3$, patrón $(1,1,1,2)$.
- Causa: una parte fina de tamaño cuatro debe nacer en el piso dos. Sin nacimientos pagaría tres veces.

## 5. Ladrillos con nacimientos desde celdas reservadas

- Es el Teorema C. Casi basta en INV: 1.009 de 1.010 y 341 de 341. En DC no ayuda: 332 de 341.
- La falla de INV (`caso_falla.py`) tiene PVE por MILP. Su pila funde tres ladrillos vivos en uno.
- No armé un modelo certificable con fusiones de ladrillos vivos.

## 6. Modelo fino: el D′ del espacio simple con filas de peso

- Idea: la pila es una pila fina del espacio simple $S$. Cada fila es un punto. Un doble pesa dos.
  Una parte pesa dos veces sus puntos menos sus unidades. Las pilas reales tienen esa forma.
- Falla: en la grilla con patrón DC obliga el perfil real, que no anida. La pila correcta usa partes gruesas $3$ y $1$ sin unidad.
- Conclusión: hacen falta partes impares "virtuales". El Lema M las permite: un ladrillo grueso puede perder una sola celda.

## 7. D′ de los dobles con una marca por unidad

- Idea: cada unidad de $L_0$ ocupa una parte por piso, como en el Teorema P, pero sobre D′ de los dobles.
- Falla: es un problema de transporte entre pisos y tamaños. Con $u_0=1$ y dos ladrillos del mismo tamaño en los mismos pisos no hay solución.
- Salida: las marcas no gastan unidades. Un ladrillo marcado retiene media celda de su doble saliente. Eso es el paso 2 del Algoritmo V.

## 8. D′ en tiempo grueso sobre el tablero doblado

- Idea: correr D′ con las necesidades gruesas $R^T_i$ y etiquetas estrictas sobre $K$ filas completas y dos filas por longitud.
- Sirve en los dos contraejemplos a las pistas (`contra_pistas.py`).
- Falla como teorema: pide necesidades estrictas, y con rectas de una sola paridad empatan. Pide $J<x$, falso con rectas largas.
  La holgura medida sobre un sub-tablero no alcanza: $34-21<23$ en el caso de $\mathrm{PG}(2,7)$.
- Reemplazo: el perfil a medias. Agrupa los niveles de a dos y las filas gemelas de a dos. Ahí D3 es la desigualdad (1).

## 9. Patrón INV desacoplado

- Idea: capa gruesa con pistas para todas las unidades y final en $N_1=N|(L_0\cup U_e)$; arriba, D′ fino de $N_1$.
- Falla: el último piso grueso de una pila comprimida tiene ladrillos grandes. El primer piso fino de arriba debería cubrirlos.
  Las pilas de $N_1$ no traen esas partes.

## 10. Reparto de partes chicas sin rodar

- Sin rodadura los bolsillos quedan partidos. Con unidades en $L_0$ salían 234 de 300 (`exp_g0.py`, versión previa).
- Con rodadura: 257. Con marcas elegidas por paridad del piso: 293.
- Las fallas restantes tienen varios ladrillos que pierden a la vez y pocas partes impares.

## 11. Probar el paso 4 con unidades en $L_0$

- Con una sola cola por piso el reparto existe si hay unos de sobra. Basta $O_0\ge x+O_1$ y $E_1+(O_0-x-O_1)/2\ge x$.
- En casos densos $O_0=O_1$: cada piso lleva exactamente $u_0$ partes impares. Ahí el reparto es rígido y no lo probé.
- El Teorema W usa la salida fácil: con $u_0\ge7|D|+4$ la cola tiene lugar para todos los treses y doses.

## 12. Recortes múltiples

- Un recorte paga el nivel más alto de una recta con una parte fina grande. Pide un ladrillo de apoyo en el primer piso grueso.
- Con más de dos recortes hacen falta más ladrillos de apoyo que los que D′ da. Es otra vez la pared.
- En pruebas grandes con muchos dobles el paso 4 falla en 30 de 150 (`exp_v2_13.log`). Casi todas tienen $H$ par y $\sigma>0$.

## 13. Reglas de elección que descarté

- "Recta terminal de los dobles": los perfiles chicos no distinguen rectas terminales (1.496 rectas sin falla en DC).
- "Todos los ladrillos nacen en el piso uno" en DC: obliga ladrillos gruesos dentro de los pisos finos. Con unidades genéricas es imposible.
- "Partes finas de tamaño a lo sumo dos": falla si el presupuesto supera a las rectas impares (grilla, `caso_grilla2.py`).

## 14. Probar la terminación del D′ bicolor de `MA` con el perfil a medias

- Idea: el D′ a medias es un D′ bicolor fundido. La Proposición V1.1 prueba que termina.
- Falla 1: el proceso fundido no da cadenas de un solo color. No da la condición (B1) de `MA` por color.
- Falla 2: con una unidad cada piso lleva exactamente una parte impar (Lema 14.3 de `RESULTADO.md`).
  El marcado por prefijos no reserva esa pista. El paso 4 falla en el testigo de (F3) (`prueba_f3.log`).
- Salida parcial: con una unidad, reservar primero la cadena impar. Es el Algoritmo H de `MA`. Queda el enunciado (E).

## 15. Probar (E) con cargos por reserva

- Idea: repetir el Lema H4 de `MA` con la fase 1 sin desperdicio.
- Resultado: el cobro baja de $\binom{J_E+J_O}2$ a $\binom{J_E}2+J_EJ_O$ (Proposición 14.5, salvo detalles).
- Falla: el término cruzado queda. En el testigo de (F3) la hipótesis pide 66 y hay 49. D′ igual termina.
- Las tres cotas geométricas de $E_1$ cubren cada sumando, no la suma. Falta una cuenta por rondas.
