# Revisión de M↑, segunda ronda (secciones 10 a 12, 15 y 16)

Revisor independiente y adversarial. Trabajé solo.
Texto revisado: `RESULTADO_congelado.md` de esta carpeta (secciones 10 a 12).
La Proposición 15.1 y el Lema R salen del original cerrado (`avances-2026-11-28/m-arriba/RESULTADO.md`, secciones 15 y 16).
No usé código del autor para ningún veredicto. Su código sólo produjo pilas en el muestreo de la sección 5. Mi verificador las juzgó.

## Veredictos

| Enunciado | Veredicto |
|---|---|
| Teorema P″ (sistema bicolor con (B1)–(B4) da PVE toda gruesa) | **Probado.** No hallé huecos. Control propio: 45.553 sistemas, cero fallas. |
| Teorema Q (pisos finos de arena + sistema bicolor) | **Probado.** Control propio: 41.091 pilas, cero fallas. |
| Lema S1 | **Probado.** Es un conteo de filas completas. |
| Lema S2 | **Probado.** Es (E1) para cualquier familia de rectas con $m_L\le|L\cap X|$. |
| Lema S3 | **Probado.** Rehíce (a), (b) y (c). Control: 1.592 instancias, cero fallas. |
| Contraejemplos cubiertos (10.4) | **Probado.** PG(2,7), $n=23$: el sistema del texto cumple (B1)–(B4) y su pila verifica. Caso $n=21$: hallé 10 sistemas bicolores y sus 10 pilas verifican. |
| Evidencia del algoritmo explícito (muestreo) | **Confirmada en la muestra.** 2.900 perfiles de 9 puntos y 3.300 de 10 puntos: toda pila pasó mi verificador. |
| Proposición 15.1 | **Probado salvo un detalle.** La prueba cubre el D′ con recorte. El texto la enuncia para `bicolor.py`, sin recorte. Ver 6. |
| Lema R | **Probado.** Rehíce la prueba. Control exacto: 4.328 instancias, cero fallas. |

## 1. Teorema P″

Releí los cinco pasos. Cada afirmación se sostiene.

- Lema de zonas. Correcto, también en el último bloque. Un corte superior es menor que $W_{s+1}=W_s-2$.
  Entonces $l'<b-2$ cuando $b=W_s$. El borde no es corte, pero no hace falta.
- Paso 2. La arena alcanza. Cuenta propia: los bolsillos nuevos suman $A_s-2+2a+2e+3o$.
  Aquí $a$ cuenta ítems afectados que siguen, $e$ pares que mueren y $o$ impares que mueren.
  Si $a=e=o=0$, la suma es $A_{s+1}\ge0$ por (B2). Si no, es $\ge A_s\ge0$.
- Paso 3. Si $\Delta_t=2$, el bolsillo siguiente tiene al menos 2. La quita desde la derecha no cruza el ítem. Entonces $D_t=0$.
  En particular un resto queda en $(a,a+2]$ sin corrimiento. Cumple el lema de zonas.
- Paso 4. $\pi$ no crece al unir bolsillos con masa par ni al quitar desde la derecha. Un impar que muere suma a lo sumo uno.
  $\sum_s\#\{\ell_1<s\}=D_O$. Cada cadena par con $\ell_1<x$ deja un solo resto, durante un piso. Entonces $\sum\rho_s=n_E$.
  Cuenta propia de $\sum_sA_s=2b_E+b_O$: los ladrillos impares suman $\sum m^2-b_O$ y los pares $\sum m(m+1)-2b_E$.
- Paso 5 y (B4). Un piso sin ladrillos tiene total $\ge K\ge3$ y al menos dos partes. Un piso con ladrillo y arena tiene dos partes.
- Observación de 10.2 (unidades en $L_0$): $R^O_1=u_0x-b_O$ y $A_1\equiv u_0+n_O\pmod 2$. Correcta.
- Hipótesis implícitas: el teorema usa (A), es decir $H=2x$ y $\sigma=0$ (sección 10.1). El enunciado no las repite. Es redacción.

Control (`rv_P2.py`). Geometrías del catálogo de 7 a 10 puntos y subconjuntos de PG(2,q), $q\le7$.
Pesos al azar con unidades colineales, en $L_0$ o en otra recta. Se exige $H$ par y (A).
Para cada perfil enumeré familias de cadenas por color. Filtré (B1)–(B4) con código propio.
Armé la pila con la regla literal de la prueba. El orden del piso 1 es al azar. Los unos se reparten al azar entre bolsillos.
Verifiqué ventanas, ideal de orden, pureza y función de Hilbert contra $h$ por conteo de conjuntos generadores.

| Corrida | Perfiles | Sistemas con (B1)–(B4) | Fallas |
|---|---|---|---|
| catálogo, semilla 1 | 194 | 1.234 | 0 |
| catálogo, semilla 2 | 2.674 | 16.444 | 0 |
| PG(2,q), semilla 3 | 1.052 | 15.373 | 0 |
| catálogo, semilla 5, con rasgos | 2.029 | 12.502 | 0 |

Casos borde presentes en la semilla 5 (contados por construcción; cada sistema se arma dos veces):
$\epsilon=1$: 3.618; $K=3$: 8.480; quita que corre ítems ($D_t>0$): 15.446; pisos con resto: 43.576;
igualdad en (B3), $\sum\pi_s=b_O$: 18.169.

Sanidad (`rv_sanidad.py`). Con (B3) violada, la construcción se traba en el paso 4 en 696 de 869 casos.
Con (B4) violada sale un piso de una sola parte. Pilas alteradas a mano: el verificador las rechaza.

No hallé contraejemplo. No hallé un paso que falle.

## 2. Teorema Q

- Ventanas: correctas. Abajo hay partes $\le2$ con espesor uno y partes $\le3$ con espesor dos.
- Área: los ladrillos gruesos suman $T-2b_E-b_O$. La arena gruesa es $2b_E'+b_O'$ por (Q3).
- Conteo: rehíce $c=2$ y $c=3$. Para $c\ge4$ no hay partes finas.
- El paso 4 de P″ se aplica con $b_O',b_E'$. Pide exactamente (B3) con esos valores.

Control (`rv_Q.py`). Pesos libres. $f=1$ si $H$ es impar y $f=2$ si no. Elegí $x_3$ y $x_2$ con (Q2) y (Q3).
Con $f=2$ los treses van al piso fino de arriba.
Resultado: 2.125 perfiles y 41.091 pilas (23.030 con $f=1$, 18.061 con $f=2$). Cero fallas.

## 3. Lemas S1, S2 y S3

- S1. El proceso impar lee su fila $f_p$ en la posición $2J_O+1$. El par la lee en $2J_E+2$.
  $L_0$ máxima da $K\ge2J_O+3$ y $K\ge2J_E+4$. Entonces $f_p=x$ y toda oferta vale $x$.
- S2. Para cada color vale $m_L\le|L\cap X|$. Dos rectas comparten a lo sumo un punto. Sale $\sum m_L\le x+\binom B2$.
- S3 (a). Cada haz por un punto de $L_0$ parte $X$. Las cotas $(K-1)/2$ y $(K-2)/2$ usan $L_0$ máxima. La suma da $xK/(K-1)$.
- S3 (b). Las rectas $py$ son distintas entre sí y distintas de $L_1$. Las de unidad son impares y las de doble pares. Correcto.
- S3 (c). Una recta par no pasa por unidades. Si corta a $L_0$, lo hace en un doble. El otro caso mejora la cota.

Control (`rv_S_R.py`): 1.592 instancias con unidades en $L_0$ máxima. S2 en cada color y nivel, S3 (a), (b) y (c). Cero fallas.

## 4. Contraejemplos de 10.4

PG(2,7), $n=23$ (`rv_pg7.py`, `rv_pg7.log`). Rehíce la instancia desde `rev_contra2.log` con código propio.
Perfil propio: $K=9$, $x=7$, $R^O=(15,2,1)$, $R^E=(2,1)$, $b_O=34$, $b_E=5$. (A) vale.
El sistema del texto cumple (B1)–(B4): $\epsilon=0$, $D_O=6\le34$, $n_E=1\le5$.
Los ladrillos suman $19,12,6,\dots,6$, como dice el texto. Armé 200 pilas con órdenes al azar. Todas verifican contra $h$.

Caso $n=21$ (`rv_n21.py`, `rv_n21.log`). El texto sólo cita el D′ bicolor del autor.
Lo rehíce sin su código: $x=5$, $R^O=(6,1)$, $R^E=(1)$, $b_O=49$, $b_E=1$.
Enumeré todos los sistemas. Hay 10 con (B1)–(B4), por ejemplo impares $(3,1),(3)$ y par $(1)$. Las 10 pilas verifican.

## 5. Muestreo de la evidencia (secciones 11.2 y 12.3)

`rv_muestreo.py` corre el algoritmo del autor (`control_final.resolver` y la pila fina de `control_todo`).
Cada pila pasa por mi verificador. En 9 puntos comparo con $h$ por conteo en la geometría del perfil.
En 10 puntos el archivo sólo guarda perfiles. Comparo con $h$ por la fórmula del Lema 7.1.
Esa fórmula coincidió con el conteo en todas las geometrías de mis corridas.

| Muestra | Perfiles | Resultado |
|---|---|---|
| 9 puntos (de 5.985), semillas 1 y 2 | 400 + 2.500 | todas aceptadas: fina 925, arena 1.798, bloques 155, haz 3, otra terminal 19 |
| 10 puntos (de 15.119), semillas 1 y 2 | 300 + 3.000 | todas aceptadas: fina 842, arena 2.256, bloques 160, otra terminal 42 |

El perfil pendiente ($n=11$, $K=5$, seis rectas de masa 5) con la pila a mano del texto: mi verificador la acepta (`rv_pendiente.log`).
Observación: «otra terminal» no es M↑ literal. El texto ya lo dice.

## 6. Proposición 15.1 (original, sección 15.2)

Rehíce cada paso.

- Tablero. Las posiciones pares de las filas unitarias ordenadas forman el tablero fino de `DC`.
  Esto vale con $K$ par y con $K$ impar.
- Un retiro regular quita $2q+2$ posiciones iniciales y conserva la paridad de las restantes.
- Una salida quita filas unitarias consecutivas: dos, o cuatro en el nivel uno. Eso quita una o dos posiciones pares.
  Son las filas finas suficientes más cortas. Entonces el proceso par, corrido primero, es el D′ fino del subperfil par.
- (H1): $K_f\ge p_L\ge J_E+2$. Una recta con $J_E+2$ dobles tiene a lo sumo uno en $L_0$. Entonces $x\ge J_E+1$.
- (H2): S2 da $R-x\le\binom B2-iB$. Con $B\ge1$ eso es menor que $B+(i+1)\binom B2$. Con $B=0$ vale $R_i=0$.
- (H3): quitar las rectas impares suma términos $\binom{p_L}2-1\ge0$. La cota de V1.1 crece con $J$.
- Rehíce la Proposición V1.1 de `DC` en sus tres casos. Es correcta. El Lema 9.2′ ya tiene revisión: «probado» (`revision/continuacion/avances-2/INFORME.md`, observación 16).

**Detalle pendiente.** El Lema 9.2′ trata el D′ con recorte de niveles finales nulos. El texto enuncia la proposición para el proceso de `bicolor.py`, que no recorta.
El recorte cambia la corrida. Mi D′ propio (`rv_15.py`, `rv_15_grande.log`) da cadenas distintas en 1 de 1.091 instancias grandes.
En ese caso también termina. La prueba cubre la versión con recorte. Para la versión sin recorte hace falta un argumento aparte.
Arreglo simple: definir el D′ bicolor con recorte.

Control propio (`rv_15.py`). Escribí el D′ comprimido de `INF`, sección 2, y el proceso par sobre filas unitarias de la sección 11.1.
Resultado: 1.604 instancias chicas y 1.091 grandes (PG(2,q), $q\le13$, hasta 74 puntos). Las cuatro variantes terminaron en todas.
La versión unitaria y la fina dieron las mismas cadenas en todas. Las cadenas cumplen (B1) par y decrecen salvo empates en $x$.

## 7. Lema R (original, sección 16)

- Lema de arreglos. Rehíce las dos direcciones. (M2) da $\ell_{i,c}>\ell_{i,c+1}$, salvo empates en $x$. (M4) es (B2).
- Prueba. La clase de $L\ni y_s$ en la pila real mide $2r+1$, $2r+2$ o $2r$. Las etiquetas son $r$, $r$ y $r-1$.
  Una recta par que no corta a $L_0$ tiene $m_L+1$ puntos de $X$. Sus etiquetas recorren $m_L-1,\dots,0,-1$. (M3) vale.
  Las clases de cada piso suman $n-2s$. Entonces vale (M4) para cada orden.
- Promedio. $P(y_s\in L)=t/x$ no depende de $s$. Dado eso, $r$ es hipergeométrica con $x-s$ extracciones.
  Menos extracciones bajan $r$ en ley (M1), y una menos baja $r$ a lo sumo en uno (M2).
- Alcance: el lema da sólo una solución fraccionaria. No da cadenas ni sistema bicolor. El texto ya lo dice.

Control (`rv_S_R.py`): arreglo promedio exacto con fracciones, por fórmula hipergeométrica, en 4.328 geometrías con $x\le9$. (M1)–(M4) valen en todas.

## 8. Detalles menores

- El enunciado de P″ no repite las hipótesis de 10.1 ($H=2x$ y (A)). La prueba las usa en el paso 4.
- En 11.1 dice «una salida quita las dos filas unitarias suficientes más cortas». En el nivel uno son cuatro. `bicolor.py` quita cuatro.
- La tabla 10 dice «Control: cada pila hallada pasó el verificador». Eso es evidencia del algoritmo, no del teorema. El teorema no la necesita.

## 9. Programas del revisor

Todos están en esta carpeta. Son propios: no importan código del autor, salvo `rv_muestreo.py`, que usa el autor sólo para producir pilas.

| Programa | Registro | Contenido |
|---|---|---|
| `rv_nucleo.py` | — | $h$ por conteo, fórmula del Lema 7.1, verificador de ideales, ventanas, perfil, (B1)–(B4), construcción literal de P″ |
| `rv_geo.py` | — | PG(2,q), restricción, catálogo |
| `rv_P2.py` | `rv_P2_*.log` | control adversarial de P″ |
| `rv_Q.py` | `rv_Q_catalogo_4.log` | control adversarial de Q |
| `rv_sanidad.py` | `rv_sanidad.log` | sanidad del verificador |
| `rv_pg7.py` | `rv_pg7.log`, `rv_pg7_perfiles.json` | PG(2,7) con $n=23$ y perfil del caso $n=21$ |
| `rv_n21.py` | `rv_n21.log` | todos los sistemas bicolores del caso $n=21$ |
| `rv_S_R.py` | `rv_S_R.log` | Lemas S2 y S3; Lema R exacto |
| `rv_muestreo.py` | `rv_muestreo_1.log`, `rv_muestreo_2.log` | muestreo de la evidencia del autor |
| `rv_15.py` | `rv_15.log`, `rv_15_grande.log` | D′ propio: Proposición 15.1, con y sin recorte |
| — | `rv_pendiente.log` | pila a mano del perfil pendiente |

Cada corrida fue de un solo hilo y tardó menos de dos minutos. No quedan procesos corriendo.
