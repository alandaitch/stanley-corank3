# Propuesta: pilas que terminan en una recta completa

Fecha: 28 de noviembre de 2026.
`CP` abrevia `../../continuacion-ponderada`. `C27` abrevia `../../continuacion-2026-11-27`.
Los registros citados están en `registros/`. Los programas se describen en `LEEME.md`.

## 0. Resumen

- No encontré ninguna $N$ sin ideal puro. No hay contraejemplo a Stanley.
- La Conjetura A (pila real en un eje) no falló en ninguna instancia.
- Toda regla que fija la pila de A falló. Las fallas aparecen con pesos grandes y dispares.
  Esto incluye una regla nueva (R) que pasó 496.449 instancias exhaustivas y cayó con masa 71.
- Entre las clases ensayadas, la más chica que no falló es $A_L$: pilas de A cuyo resto final es una recta completa.
- La relajación virtual (escaleras libres, espesores reales) linealiza las cuentas.
  Pero no reemplaza elegir el orden: con orden fijado falla en masa 16 y masa 18.
- Propongo dos conjeturas: $A_L$ (real) y $V_L$ (virtual, más débil). El plan apunta a $V_L$.

## 1. Pila virtual con espesores (PVE)

Sea $N$ ponderada de rango tres, sin lazos, con masa total $n$ y $d=n-3$.
Una PVE es una lista de pisos $(\tau_s,\pi_s)$, $s=1,\ldots,k$.

- $\tau_s\ge1$ es el espesor. Escribimos $c_s=\tau_1+\cdots+\tau_s$ y $W_s=n-c_s$.
- $\pi_s$ es una composición de $W_s$ con al menos dos partes.
- Ventanas: cada corte $l'$ de $\pi_{s+1}$ tiene un corte $l$ de $\pi_s$ con $l'\le l\le l'+\tau_{s+1}$.

Su ideal es $\Gamma=\bigcup_s E(\pi_s)\times[c_{s-1},c_s)$.
Una pila real es la PVE cuyas composiciones son contracciones.
El certificado D′ es una PVE con todos los espesores iguales a uno.
Las PVE son exactamente los ideales puros con todas las secciones $z=$ cte puras.

**Lema 1.** $\Gamma$ es un ideal puro de grado $d$.
Su función de Hilbert es $h(M)$ si y sólo si, para $3\le\mu\le n$,
$$
\#\{(s,w):w\in\pi_s,\ \tau_s+w=\mu\}-\#\{(s,w):w\in\pi_s,\ w=\mu\}
-\sum_s(|\pi_s|-1)[\tau_s=\mu]+[W_k=\mu]=\lambda_\mu-\pi_\mu .\tag{N}
$$
Aquí $\lambda_\mu$ cuenta rectas de masa $\mu$ y $\pi_\mu=\sum_{a_p=\mu}(d_p-1)$.

*Prueba.* El cierre y la pureza son los del Teorema 1 de `../../RESULTADO.md`.
Sólo usan las ventanas (Lema 4 de ese archivo) y $W_s=n-c_s$.
La suma por franjas da
$$(1-y)^3P_\Gamma=1-y^{c_k}+\sum_{s}\sum_{w\in\pi_s}\big(y^{n-w}-y^{n-\tau_s-w}\big)
+\sum_s(|\pi_s|-1)(y^{n-\tau_s}-y^n).$$
El numerador de $H_N$ es $1-\sum_Ly^{n-w(L)}+\sum_p(d_p-1)(y^{n-a_p}-y^n)+Dy^n$.
Ver `CP/hall/PANALES_GENERICOS.md`, fórmula (1).
Ambos polinomios tienen grado a lo sumo $d$.
Si coinciden los coeficientes de grado $\le d$, la diferencia de numeradores vive en grados $\ge n-2$.
Entonces se anula, como en la sección 4 de `C27/informe.md`.
Los grados $\le d$ corresponden a las masas $\mu\ge3$. $\square$

(N) no menciona la geometría. Cada parte $w$ de un piso de espesor $\tau$ es una flecha de $w$ a $w+\tau$.
Basta reproducir la lista firmada $\lambda-\pi$ con el balance de flechas.

Dos programas deciden si existe una PVE con espesores dados.
`milp.py` (función `buscar_pve`) usa HiGHS. `pve_directo.py` enumera particiones y órdenes.
Coincidieron en 40 comparaciones al azar y en todos los negativos citados abajo.
Cada PVE hallada se verificó contra $h$: cierre, pureza y conteo por grado.

## 2. Qué falla

### 2.1 Reglas para pilas reales

Experimento 1 (`exp_reglas.py`): todas las geometrías del catálogo, todos los pesos acotados.

| Clase | m=6, pesos ≤3 (6.561) | m=7, pesos ≤3 (50.301) | m=8, pesos ≤2 (17.408) |
|---|---:|---:|---:|
| A (pila libre) | 0 | 0 | 0 |
| grupos decrecientes | 0 | 0 | 0 |
| grupos crecientes | 0 | 0 | 0 |
| primer centro libre, después el más pesado | 0 | 0 | 0 |
| recta final de masa máxima | 0 | 0 | 0 |
| siempre el más pesado | 5 | 82 | 2 |
| siempre el más liviano | 515 | 5.670 | 165 |
| más pesado y grupos decrecientes | 11 | 156 | 5 |
| recta final máxima y grupos decrecientes | 0 | 91 | 0 |
| cualquier punto puede ser el primer centro | 3 | 489 | 232 |
| cualquier orden de borrado (m≤6) | 5.183 | – | – |

Las cifras cuentan instancias sin pila de la clase.
El ideal de A se verificó contra $h$ en 1.488 instancias. Todas dieron bien.

Experimento 11 (`exp_adv_reglas.py`): ascenso de colinas sobre los pesos.
El objetivo es la holgura: cuántos primeros pasos completan una pila de la clase.
Refutó todas las clases que sobrevivían en la tabla.

| Clase | Falla hallada | Registro |
|---|---|---|
| grupos decrecientes | 10 puntos de PG(2,3), masa 103; 9 puntos, masa 86 | `adv_gdesc_pg3.json`, `adv_gdesc_cat9.json` |
| grupos crecientes | 10 puntos de PG(2,3), masa 80 | `adv_gasc_pg3.json` |
| primer centro libre, después el más pesado | 7 puntos, recta $\{2,\ldots,6\}$, pesos 5,5,4,15,4,4,3 | `adv_desc1_cat7.json`, `adv_desc1_cat8.json` |
| recta final de masa máxima | Fano con pesos 5,10,20 y 1,2,3,4 | `CP/local/RESTO_FANO.md`, `p4_real.json` |
| regla R (sección 3) | Fano con pesos 16,14,11,9,10,6,5, masa 71 | `adv_p4_cat7.json`, `adv_p4_pg3.json` |

En todas estas fallas existe una pila de A.
Los vectores $h$ se calcularon por dos métodos (`geom.py`): generadores y borrado-contracción.

### 2.2 La relajación virtual con orden fijado

- **Orden prescrito.** Ejemplo de `CP/local/PALOMAR_CONJETURA_C.md` con $m=2$, masa 16.
  Con el orden $x_1,x_2,z$ no existe PVE (dos métodos). Con $z,x_1,x_2$ sí existe.
- **Recta final máxima y borrado decreciente (Conjetura P).** Falla en el soporte de PALOMAR con $m=3$.
  Rectas $\{z,x_i,a_i\}$, $\{x_1,x_2,x_3\}$ y $\{a_1,a_2,a_3\}$. Pesos $z=3$, $x_i=1$, $a=(2,4,6)$. Masa 18.
  La recta de anclas es la única de masa máxima (12).
  Los seis desempates de $x_1,x_2,x_3$ carecen de PVE (dos métodos, `palomar_chico.json`).
  El vector es $h=(1,3,6,10,15,21,27,33,38,42,44,42,38,30,21,10)$.
- **Orden global decreciente (P2).** Recta $\{1,\ldots,5\}$ y pesos $2,1,1,1,1,3$ en seis puntos.
  Borrar 5 y luego 0 no admite PVE (dos métodos). Ese orden destruye la recta larga.

La relajación ayuda cuando el orden es bueno.
En 2.000 instancias de ocho puntos al azar (masa ≤26), la pila real de P falla en 4. Las 4 tienen PVE (`refutar_cat8.json`).
En 6.561 instancias exhaustivas de seis puntos, la pila real de P falla para algún desempate en 22. La PVE existe para todos (`ordenes_6_3.json`).
En 18 instancias de PALOMAR sin pila real para P, 17 tienen PVE para P (`palomar_chico.json`).
En `RESTO_FANO` con $U=2,3,4$ la pila real con recta $L$ falla y la PVE existe (`fano_resto_*_desc.json`).
Con $U=11$ la programación entera no decidió en 900 segundos.

## 3. Conjeturas propuestas

**Conjetura $A_L$.** Toda $N$ admite una pila real anidada cuyo resto final es una recta completa $L$ de $N$.
Equivalentemente: existe $L$ y un orden de los puntos fuera de $L$ con pila real que borra exactamente esos puntos.

**Conjetura $V_L$.** Toda $N$ admite una recta $L$ y un orden de los puntos fuera de $L$ con una PVE de espesores iguales a sus pesos y $W_k=w(L)$.

$A_L\Rightarrow V_L\Rightarrow$ Stanley en corrango tres, por el Lema 1.
$A_L$ es una subclase propia de A: A permite terminar en una parte de una recta.

**Por qué esta forma.** Fijar $L$ fija el último piso: $W_k=w(L)$.
Es la forma de D′, que usa una recta de longitud máxima.
Así $V_L$ contiene los dos casos resueltos: pesos uno (D′) y peso común (D′ dilatado).
La elección libre queda en dos datos discretos: la recta $L$ y el orden.
Las fallas de la sección 2 muestran que ninguno de los dos se puede fijar de antemano por una regla simple.

**La regla R, descartada.** R elige libremente $L$ y borra fuera de ella por peso no creciente.
Pasó todo lo exhaustivo: $m=7$ con pesos ≤3 (50.301) y $m=8$ con pesos ≤3 (446.148).
Pasó 2.702 instancias de nueve puntos y 1.727 de diez.
Pasó las 33 instancias duras de `p4_real.json`, que refutan las otras reglas.
El ascenso de colinas la refutó en Fano (masa 152, reducida a 71 por `exp_reducir_r.py`) y en 12 y 13 puntos de PG(2,3).
En todas esas fallas vale $A_L$ (sección 4).
La versión virtual de R quedó sin decidir en la falla de masa 71.
El MILP no decidió en 2.400 segundos para ninguna de las siete rectas (`v_fano_*.json`).

## 4. Evidencia para $A_L$

Las clases R y "recta final de masa máxima" están contenidas en $A_L$. Sus éxitos cuentan para $A_L$.

| Prueba | Instancias | Fallas de $A_L$ | Registro |
|---|---:|---:|---|
| Catálogo completo, $m=6$ y $m=7$, pesos ≤3 (vía recta final máxima) | 56.862 | 0 | `reglas_6_3.json`, `reglas_7_3.json` |
| Catálogo completo, $m=8$, pesos ≤2 (vía recta final máxima) | 17.408 | 0 | `reglas_8_2.json` |
| Catálogo completo, $m=7$ y $m=8$, pesos ≤3 (vía R) | 496.449 | 0 | `p4_exh_7_3.json`, `p4_exh_8_3.json` |
| Nueve y diez puntos al azar, cuatro modos de pesos (vía R) | 4.429 | 0 | `p4_cat9.json`, `p4_cat10.json` |
| Instancias duras: obstrucciones del corpus y fallas de todas las reglas | 39 | 0 | `p4_real.json` |
| Ascenso de colinas contra $A_L$: 7 y 8 puntos, y 9 a 13 puntos de PG(2,3) | 560 geometrías, 112.000 evaluaciones | 0 | `adv_AL_cat7.json`, `adv_AL_cat8.json`, `adv_AL_pg3.json` |

Las 39 instancias duras incluyen `RESTO_FANO` con $U=1,\ldots,11$, PALOMAR con $m=2,3,4$ (masa hasta 128),
el contraejemplo de P y las fallas de R, de grupos ordenados y del más pesado.
En el ascenso de colinas la holgura de $A_L$ nunca bajó de cinco.
Para comparar: con el mismo método R cayó en 4 de 100 geometrías de PG(2,3) y en 2 de 400 de siete puntos.

## 5. Intentos de refutación

1. Pesos grandes y dispares. Todas las reglas cayeron así. $A_L$ resistió las 39 instancias de ese tipo.
2. Ascenso de colinas directo sobre la holgura de $A_L$ (experimento 16). Sin fallas.
3. Ascenso de colinas contra A (experimento 2): 30 geometrías iniciales y 360 más con pesos grandes (`advA_cat9.json`, `advA_cat10.json`, `advA_pg3.json`). La holgura nunca bajó de diez.
4. Búsqueda de una $N$ sin ideal puro: ninguna instancia sin pila de A. No hizo falta el MILP libre.
   El MILP libre (`milp.buscar`, clase `puro`) quedó probado en instancias chicas y en vectores que no son O-sucesiones.

Límites honestos.
La exhaustividad cubre hasta ocho puntos y pesos tres.
Las muestras mayores son aleatorias o dirigidas, no exhaustivas.
No probé $A_L$ con pesos uno en espacios grandes; allí D′ ya da $V_L$.

## 6. Por qué $A_L$ y $V_L$ esquivan las obstrucciones de `CP/INTENTOS.md`

Ninguna de las dos fija una regla. Eso esquiva por construcción las obstrucciones de reglas.

| Tipo de obstrucción | Filas de `CP/INTENTOS.md` | Situación |
|---|---|---|
| Recta final prescrita | Fijar la última recta en Fano (`RESTO_FANO`). | $A_L$ elige $L$. En `RESTO_FANO` con $U=11$ sirve la recta de masa 49 que contiene la clase de peso 44. |
| Orden prescrito con pesos $2^i$ | Tres direcciones con orden prescrito (`OBSTRUCCION_C`, `PALOMAR`). | $A_L$ elige el orden. La obstrucción usa un orden fijo. |
| Dominancia y reglas uniformes | Dominancia; bandas por un centro; ápices en un orden uniforme. | $A_L$ elige la pila para cada vector de pesos. No pide un tipo común a un cono. |
| Signo con espesor uno | Tablero firmado con dos o tres dobles; demandas negativas. | Los espesores son los pesos. Un punto pesado paga su término $-(d_p-1)$ con su propio piso. |
| Holgura prestada | Placas, panales, umbrales con muchos genéricos. | No se agregan puntos. |
| Reducción a otro objeto | Levantar a un espacio simple; redondear dilatados; moldes. | Se trabaja con $N$ misma. |
| Límites de búsquedas | Semillas fijas, primer cobro, guardas iniciales, órdenes comunes. | Son límites de procedimientos, no de existencia. |

La cautela es la de A: una demostración necesita una forma de elegir $L$ y el orden.
La sección 2 muestra que esa elección debe depender de los pesos de modo fino.

## 7. Plan de demostración

El plan apunta a $V_L$ por inducción sobre el número de puntos fuera de $L$.

| Paso | Contenido | Dificultad |
|---|---|---|
| 1 | Lema 1 escrito arriba. Falta una revisión independiente. | Hecho. |
| 2 | Hipótesis inductiva con pared: para $N$, $L$ y una composición $\sigma$ dada de $n$, existe una PVE de $N$ cuyo primer piso cabe en la ventana de $\sigma$. Medir qué $\sigma$ son alcanzables. | Media. Es computable con `milp.py` (parámetro `piso0`). |
| 3 | Paso inductivo: agregar un punto $p$ fuera de $L$. El piso nuevo tiene espesor $a_p$ y composición libre. Las cuentas (N) cambian por las rectas por $p$ y el término $d_p-1$. | Difícil. Es el centro del problema. |
| 4 | Elección de $L$. En las fallas de P y de la recta máxima, la primera recta útil de R contiene la clase más pesada (`RESTO_FANO`, PALOMAR). Medir si siempre sirve una recta por la clase más pesada. | Media. Primero experimental. |
| 5 | Desigualdades geométricas ponderadas, versiones de (1) y (2) del lema 1 de `C27/informe.md`. Sin ellas el problema numérico falla (`CP/raiz/TABLERO_DE_RAYOS.md`). | Media. |
| 6 | Un solo punto pesado fuera de $L$. Es el caso abierto de `CP/geometry/ESCALA_CRITICA.md`. | Difícil, pero acotado. |

**Primer paso concreto.** Calcular, para todas las geometrías de hasta ocho puntos y pesos hasta tres, el conjunto de paredes alcanzables del paso 2.
Buscar una descripción cerrada de ese conjunto en términos de $L$ y de los grupos por el punto más pesado.
Si la descripción es monótona al agregar un punto, el paso 3 se reduce a una comparación de ventanas.
