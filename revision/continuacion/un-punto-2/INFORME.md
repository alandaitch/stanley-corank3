# Revisión adversaria: un punto pesado (2)

Fecha: 28 de noviembre de 2026. Material: `avances-2026-11-28/un-punto-pesado-2/RESULTADO.md`.
Revisé cada prueba a mano. Verifiqué con código propio. No importé código del autor.
Usé el archivo de datos `catalog3_10.pkl` solo como lista de geometrías.

## Veredictos

| Resultado | Veredicto |
|---|---|
| Lema P | probado |
| Corolario P1 | probado |
| Observación P2 e idea I4 | probado |
| Fórmula de $c_\mu$ | probado |
| Signo de $c_\mu$ | probado salvo detalles (obs. 3) |
| Lema E | probado |
| Corolario E1 | probado salvo detalles (obs. 5 y 6) |
| Teorema T | probado |
| Corolario T1 | probado |
| Corolario T2 | probado |
| Corolario T3 | probado |
| Holgura exacta (sección 3.2) | probado |
| Conjetura de la pared (conjetura P) | no probado; sin contraejemplo en mi búsqueda |

No hallé errores graves. No hallé contraejemplos.

## Observaciones

1. **Lema P.** El cierre, la pureza y la serie son correctos. La pureza usa $h_{W-3}(Q^*)>0$. Vale porque $Q$ no tiene lazos.
2. **(F1) y $H_{E(\pi)}=H_P$.** Los controlé con mi propio vector $h$. Hubo 276 casos de (F1) y 281 órdenes de rayos. Hubo 0 fallas. Mi vector $h$ coincide con la enumeración de independientes en 5 casos.
3. **Signo de $c_\mu$.** El argumento usa $W_k=a+g_L$. Con $W_k$ libre puede salir $c_\mu=-1$. Ocurre si $a+\max g_i\le\mu<W_k$ y no hay exteriores mayores que $\mu$. Agregá la hipótesis al enunciado.
4. **Lema E.** Rehice cada paso. La cota $a\ge W$ se usa dos veces: en $2a>n-1$ y en $W-s<a$ con $s=1$. Las dos son necesarias para la regla de estiramiento (obs. 7).
5. **Corolario E1, recíproco.** El texto dice "restar una unidad conserva todo". Falta pedir $W_k\ge a+2$ en $N(a+1)$. Con esa hipótesis la prueba es la misma.
6. **Resumen, fila del lema E.** "La existencia no depende de $a$" exagera. El lema solo cubre pilas con $W_k\ge a+1$. No dice nada de pilas con $W_k\le a$. Tampoco prueba que exista una pila en $a=W$.
7. **Contraejemplo a la regla con $a=W-1$.** Sea $N$ una recta de $W-1$ puntos, un punto $u$ fuera y $p$ fuera. Tomá $a=W-1$.
   Ejemplo con 7 puntos: recta $\{2,\dots,6\}$, $p=0$, $a=5$, $W_k=6$. La pila $(1^5,5),(5,4),(5,3),(5,2),(5,1)$ verifica contra $h$.
   El estiramiento da $(1^5,6),(6,4)$. El corte 6 no tiene corte 6 ni 7 abajo. La ventana se rompe en $s=1$.
   Con 4 puntos en posición general y $a=2$: la pila $(2,2),(1,1,1)$ tiene dos partes grandes en un piso.
   La familia sigue para todo $W\ge3$. Es la ruptura del argumento, no del enunciado. En todos esos casos $N(a+1)$ tiene pila.
8. **Teorema T.** Las marcas de la fila $y+1$ son un subconjunto de las de la fila $y$. Así la regla de apoyo vale con holgura. La cuenta $\sum_w w\,b_w=\sum_{i<j}g_ig_j$ es correcta: cada exterior corta cada rayo a lo sumo una vez. Calculé las distancias $d(x)$ por fuerza bruta, sin el lema 1.
9. **Corolario T1.** La torre $j=c+1$ existe porque $m=\ell^*-1\le t-1$. Implementé el lema 3 según su prueba. Controlé filas y columnas de cada matriz usada.
10. **Corolarios T2 y T3.** Rehice las cuentas de ranuras. El caso $w=g/2$ (o $w=q/2$) pone dos ranuras en la misma torre. La cuenta sigue bien. Las desigualdades valen para $3\le q\le200$.
11. **Conteo de certificados T en el catálogo.** Hallé 536 de 1.013 perfiles. El autor informa 524 de 1.020. Probé todos los órdenes de rayos. La diferencia indica una búsqueda incompleta del autor. No afecta ningún enunciado.
12. **Fallas de T.** Hasta 10 puntos, toda falla tiene a lo sumo dos rayos con $g\ge3$. Hasta 9 puntos tiene a lo sumo uno. Confirmé las dos frases. Confirmé que T falla en AG(2,4) más un punto del infinito, con $p$ afín.
13. **Búsqueda exacta en planos de orden 7.** Mi búsqueda por profundidad agotó su límite en PG(2,7), AG(2,7), PG(2,7) menos un punto y AG(2,7) más un punto del infinito. No decidí I1 allí. El teorema H vale igual en los tres primeros por T1, T2 y T3.
14. **Perfil numérico duro.** Rayos $(3,3,3,2,1,1,1)$ y exteriores $(7,5^6)$ agotan los 81 pares. Con límite bajo de nodos la búsqueda pasó a $W_k=4$. Con límite alto, los 140 órdenes tienen pila con $W_k=2$.
15. **Fuera de alcance.** No revisé la idea I3, el tablero de rayos ni `PERFORACION_TOTAL_TRANSVERSAL.md`.

## Verificación por cómputo

Verificador propio: cierre, pureza y función de Hilbert contra $h(N(a)^*)$. Calculo $h$ con conjuntos generadores. Los controles negativos fallan como deben (`t3_negativos.py`).

| Prueba | Casos | Ideales verificados | Fallas |
|---|---:|---:|---:|
| Lema P en el catálogo de 4 a 10 puntos, $a\in\{1,2,3,5,8\}$ | 1.013 perfiles | 5.065 | 0 |
| Lema P en 11 a 14 puntos, al menos tres rayos con $g\ge3$ | 233 perfiles | 1.165 | 0 |
| Pared en espacios densos de 11 a 14 puntos, exteriores lo más largas posible | 797 perfiles | 2.391 | 0 |
| Pared en perfiles numéricos con $W\le14$ y tres rayos largos | 1.522 perfiles | (no geométricos) | 0 |
| Pared en planos de orden 3 a 5, con y sin puntos del infinito | 25 pares | 75 | 0 |
| Teorema T: AG, PG y PG menos un punto, $q\in\{2,3,4,5,7\}$ | 32 construcciones | 89 | 0 |
| T2 y T3 en $q\in\{8,9\}$, $a=2$ | 4 | 4 | 0 |
| Teorema T en el catálogo hasta 10 puntos | 536 certificados | 1.608 | 0 |
| Teorema T y T1 al azar (subconjuntos de PG y espacios de rayos al azar) | 209 con T, 31 con hipótesis de T1 | 689 | 0 |
| Lema E con $a=W$, catálogo hasta 8 puntos, tres estiramientos | 161 perfiles | 644 | 0 |
| Regla del lema E con $a=W-1$ | 386.411 pilas | — | 19 rupturas (obs. 7) |

En todos los casos de la pared sirvió el orden decreciente de los rayos.
Con un límite suficiente sirvió la masa final 2.

## Programas

- `rev_base.py`: cuerpos finitos, planos, espacios al azar, vector $h$, verificador, escaleras, buscador de pilas finas y constructor del teorema T.
- `t0_identidades.py`: vector $h$ por dos métodos, (F1) y $H_E=H_P$.
- `t1_lemaP.py`: lema P y pared en el catálogo y al azar. Registros `t1_*.json`.
- `t2_torres.py`: teorema T, T1, T2 y T3 en planos y al azar. Registros `t2_*.json`.
- `t3_negativos.py`: controles negativos.
- `t4_lemaE.py`: estiramiento y rupturas con $a=W-1$. Registros `t4_lemaE_*.json`.
- `t5_pared.py`: refutación de la pared (densos, numéricos, planos). Registros `t5_*.json`. `log_t5_grandes.txt` quedó cortado en orden 7 (obs. 13).
- `t6_T_catalogo.py`: certificados T en el catálogo. Registros `t6_*.json`.
- `t7_planos_89.py`: T2 y T3 en órdenes 8 y 9. Registro `log_t7.txt`.

## Correcciones aplicadas al material

El coordinador autorizó editar `avances-2026-11-28/un-punto-pesado-2/RESULTADO.md`.
Cada cambio lleva la marca "Corrección de la revisión".

1. Resumen: la fila del lema E dice que cubre solo pilas con $W_k\ge a+1$ (obs. 6).
2. Signo de $c_\mu$: agregué la hipótesis $W_k=a+g_L$ y el caso $c_\mu=-1$ (obs. 3).
3. Corolario E1: el recíproco pide $W_k\ge a+2$ (obs. 5).
4. Nota sobre la cota después del lema E: el ejemplo con $a=W-1$ (obs. 7).
