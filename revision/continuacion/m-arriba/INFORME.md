# Revisión de `avances-2026-11-28/m-arriba/RESULTADO.md`

Fecha: 28 de noviembre de 2026.
`INF` abrevia `continuacion-2026-11-27/informe.md`. `PU` abrevia `avances-2026-11-28/pesos-uno-y-dos`.
Todos los programas de esta carpeta son propios. Sólo leen datos de otras carpetas.

## 0. Veredictos

| Resultado | Veredicto |
|---|---|
| Lema σ0 | **Probado.** |
| Teorema P | **Probado.** Una precisión de redacción en (P3), ya corregida. |
| Teorema H | **Probado.** |
| Corolario H.1 y familia de ejemplo | **Probado.** |
| Corolario H.2 | **Probado.** |
| Algoritmo H sin hipótesis: falso | **Confirmado.** 49 fallas de 4.546 en el catálogo. |
| Sin sistema de pistas con $a_0=0$, $n=21$ | **Confirmado.** |
| Conjetura P↑ | **Falsa.** Contraejemplo nuevo con $a_0=1$, $u_0=7$, $n=23$ (observación 6). |

Ninguna instancia contradice Stanley. En el contraejemplo a P↑ existe una pila toda gruesa verificada.

## 1. Observaciones

1. **Lema σ0.** Rehíce la prueba paso a paso. La identidad de pares vale: un par de unidades fuera de $L_0$ está en una sola recta secundaria.
   La cota $r(u_L)\le U_e\pm1$ vale en los dos casos. El caso $u_0\ge1$ fuerza $u_0=1$ y una recta con todas las unidades.
   El caso $u_0=0$ descarta $U_e-1$ unidades con el argumento del punto $z$. La $\sigma$ de `DG` coincide con la de `PU`, Proposición 9.1.
   La cuenta es $\lfloor K/2\rfloor=a_0+\lfloor u_0/2\rfloor$ y $h=t_e+U_e/2$.
2. **Teorema P.** Controlé los cinco pasos. Cada parte afectada pierde uno porque sólo se repiten etiquetas $x$.
   La regla de ventanas sale de la posición gruesa $2\cdot$(suma fina) menos las pistas a la izquierda.
   El conteo da $y_c=\#\{L:w(L)\ge c+2,\ w(L)\equiv c\}$. Las unidades sueltas son $|\mathcal E|$, por $b=|\mathcal E|+\sum_u(d_u-1)$.
   El Lema 1 de `INF` no usa la maximalidad de $L_0$. (P3) sólo garantiza dos partes por piso. La redacción quedó corregida en el archivo.
3. **Teorema H contra los Lemas 2 y 3 de `INF`.** Controlé cada reemplazo.
   - Primera ronda con ofertas $x$: `INF` usa $K\ge J+2$. Aquí la dan el Lema H1 y (H1).
   - Identidad (I): las anclas retiran $R^U_1+\sum_u(d_u-1)$. Las filas de haz retiran $\sum_cR^U_c$ más su desperdicio. La identidad cierra.
   - Estructura (R): las filas de haz son reservas. Un retiro regular toma siempre las filas libres más largas. (R) sigue valiendo.
   - Cobro a las reservas: las reservas de haz reciben a lo sumo $z'-\ell+p'$ cargos. Las reservas completas de la fase 1 nunca reciben cargos.
   - Fila completa libre en el estado sin filas: `INF` usa $J\le k-1$. Aquí la excluye (H3).
   - Cota final: (H2) reemplaza la desigualdad (2) de `INF`. La suma $\sum_{\ell\le Z-p}(Z-\ell)=\binom Z2-\binom p2$ es exacta.
   - Descenso estricto: la cuenta de rondas contadas sólo usa ofertas y filas. No cambia con filas de haz retiradas.
   - Caso borde $J_E=0$: sólo hace falta la fase 1. (P3) con $u_0=1$ sale de $\delta=0$ y $a_0\ge1$.
   No hallé ningún hueco.
4. **Corolario H.1.** Las rectas por un doble de $L_0$ son pares y parten $X$ en bloques de tamaño $\le J_E+1$. La cuenta de (H2) es correcta.
   La familia del ejemplo cumple $a_0=q+1-u_0\ge(u_0+1)(\mu-1)+1$ si $q\ge(u_0+1)\mu$.
   Con cúbicas, $|X|\ge12$ exige $q\ge13$ aproximadamente. El texto dice "entran"; es correcto para $q$ grande.
5. **Corolario H.2.** El hecho 4 de `PU` vale: el intervalo $[l',l'+\tau]$ queda dentro de $[1,W-1]$.
   La contracción por $z_i$ cambia $\Lambda_{c+1}$ en la cantidad de partes de tamaño $c$. La inducción cierra.
   Las condiciones de masa son necesarias para esta construcción: al violarlas el cierre falla en 167 de 500 casos.
6. **La Conjetura P↑ es falsa.** Instancia en $\mathrm{PG}(2,7)$, registro `rev_contra2.log`.
   $L_0$ es una recta completa de 8 puntos: 7 unidades y un doble. $X$ tiene 7 dobles. $n=23$, $K=9$.
   $L_0$ tiene masa máxima, empatada con una recta impar de masa 9.
   Datos: $R^U=(15,2,1)$, $R^E=(2,1)$. Tras las anclas quedan 7 filas: una completa de largo 7 y la escalera $1,\dots,6$.
   Prueba a mano. La normal necesita la cadena $(2,1)$: tres filas. Las pistas necesitan una etiqueta en el nivel tres y otra en el dos.
   El nivel uno de las pistas suma 15. Dos etiquetas suman a lo sumo $7+6=13$. Hacen falta tres.
   En total hacen falta ocho filas y hay siete. No existe sistema de pistas.
   La programación entera propia (`exacto.py`) confirma la infactibilidad. El Algoritmo H falla.
   El MILP de `PU` halla una pila toda gruesa. Mi verificador la acepta contra $h$. M↑ y Stanley valen allí.
   Consecuencia: la frase final de la sección 7 ("P↑ daría Stanley...") pierde su base. La sección 8 debe quitar "una prueba de P↑".
7. **Necesidad de las hipótesis del Teorema H.** Las hipótesis son suficientes. Medí qué pasa al quitar una sola.
   - Sin (H2), con (H1) y (H3): el Algoritmo H falla en 2 de 1.899 instancias (falta $f_p$ en la fase 2). Registro `rev_H_azar_soloH2.log`.
     Ambas tienen $x=38$, $a_0=9$, $u_0=3$, $n=97$. En ambas existe otro sistema de pistas (búsqueda exacta).
     Entonces (H2), o una cota parecida, es necesaria para el algoritmo.
   - Sin (H1), con (H2) y (H3): 625 instancias, cero fallas.
   - Sin (H3), con (H1) y (H2): 12 instancias, cero fallas.
   - La parte $a_0\ge\delta$ de (H1) es necesaria para la fase 1 por conteo de filas. No hallé instancias con $\delta>0$ y las tres hipótesis.
8. **Controles declarados.** Reproduje exactamente las 4.546 instancias del catálogo y las 49 fallas, con la misma tabla por clases.
   Las 49 fallas violan (H1) y (H2) a la vez. Todas tienen $u_0\ge3$.
9. **Detalle menor no corregido.** La tabla del resumen y la sección 7 presentan P↑ como "Evidencia". Eso no es redacción: lo dejo al autor.

## 2. Cómputo

Todo pasó por la cola de la Mac. Cada pila se verifica con `geo.verificar_pve`: cierre, pureza y función de Hilbert.
El vector $h$ sale de contar conjuntos generadores de $N$.

| Control | Programa y registro | Resultado |
|---|---|---|
| Lema σ0, catálogo de 4 a 9 puntos | `rev_sigma0.py`, `rev_sigma0.log` | 2.270.304 casos, cero fallas; tres fórmulas de $\sigma$ iguales en todos |
| Lema σ0, PG(2,2) y PG(2,3) exhaustivo | ídem | 448 y 53.248 casos, cero fallas |
| Lema σ0, PG(2,5) y PG(2,7) al azar | ídem | 316.626 y 144.715 casos, cero fallas |
| Algoritmo H y Teorema P, catálogo | `rev_catalogo.py`, `rev_catalogo.log` | 4.497 de 4.546; 49 fallas, cero con hipótesis |
| Teorema H, seis modos | `rev_H.py`, `correr_H.sh`, `rev_H_*.log` | 8.224 instancias con hipótesis, cero fallas |
| Lemas H1, H2, H3 en ejecución | ídem | cero violaciones |
| Corolario H.1 | ídem | 2.744 instancias, cero fallas |
| $L_0$ no máxima con hipótesis | ídem (modo `nomax`) | 1.191 instancias, cero fallas |
| Corolario H.2 | `rev_H2.py`, `rev_H2_cumple.log` | 1.500 de 1.500, con $r=1,2,3$ |
| Corolario H.2 sin sus condiciones | `rev_H2_viola.log` | 167 fallas de cierre en 500 |
| Ejemplos de la sección 7 | `rev_contra.py`, `rev_contra.log` | $n=21$: sin sistema, pila del MILP correcta; PG(2,5) y $x=12$: pilas correctas |
| P↑ exacta en fallas del Algoritmo H | `rev_pup.py`, `exacto.py`, `rev_pup_*.log` | catálogo 49 de 49 con sistema; azar 149 de 150; una sin sistema |
| Contraejemplo a P↑ | `rev_contra2.py`, `rev_contra2.log` | sin sistema; pila gruesa verificada |

Los modos de `rev_H.py`: `arco` (2.000), `borde` (3.000), `curva` (600), `azar` (3.000), `nomax` (1.500), `concentrado` (1.500).
`curva` usa $y=x^2$ e $y=x^3$ en $\mathrm{AG}(2,q)$, $q\in\{13,17,19\}$.
`rev_H2.py` agrega las unidades exteriores como extensiones abstractas: en el plano no hay puntos libres.

## 3. Archivos

| Archivo | Contenido |
|---|---|
| `geo.py` | PG(2,q), catálogo, vector $h$, verificador de pilas |
| `pistas_rev.py` | datos de haz, hipótesis, Algoritmo H, control del sistema, pila del Teorema P |
| `exacto.py` | búsqueda exacta de sistemas de pistas por programación entera |
| `rev_sigma0.py` | Lema σ0 |
| `rev_catalogo.py` | catálogo de 4 a 9 puntos |
| `rev_H.py`, `correr_H.sh`, `correr_2.sh` | Teorema H, Corolario H.1 y necesidad de hipótesis |
| `rev_H2.py` | Corolario H.2 |
| `rev_contra.py`, `rev_contra2.py` | ejemplos declarados y contraejemplo a P↑ |
| `rev_pup.py` | P↑ exacta |

## 4. Cambio en el archivo revisado

Un solo cambio en `avances-2026-11-28/m-arriba/RESULTADO.md`, marcado "Corrección de la revisión": precisión de (P3).
