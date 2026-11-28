# Revisión adversaria: secciones 9 y 10 de pesos uno y dos

Material: `avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md`, secciones 9 y 10, y la corrección de D6 (sección 5).
Fecha: 28 de noviembre de 2026.

## 1. Veredictos

| Resultado | Veredicto |
|---|---|
| D6 corregido (sección 5) | probado salvo detalles (obs. 1) |
| Proposición 9.1 | probado |
| Proposición 9.2 (construcción G) | probado salvo detalles (obs. 6 y 7) |
| Teorema U4 | probado |
| Corolario U4-bosque | probado (obs. 3: es una equivalencia) |
| Conjetura P12 | no probado (conjetura; obs. 9) |
| Lema 10.0 | probado |
| Teorema 10.1 | probado |
| Corolario 10.2 | probado salvo detalles (obs. 11) |
| Proposición 10.3 | probado |
| Regla M y Conjetura 10.4 | no probado (evidencia del autor; no la reproduje) |

No hallé contraejemplos dentro de ninguna hipótesis.

## 2. Observaciones

1. **D6, paso $j=2$ con $\ell^*\cap U=\emptyset$.** El texto dice: «el grupo de $\ell^*$ del segundo doble pesa dos. Así $g_2\le g_1+2$».
   Esa frase no acota $g_2$. El designado es el grupo más pesado. Puede pesar tres: una recta no pesada con tres unidades.
   Arreglo: toda recta por $p_2$ distinta de $\ell^*$ pesa a lo sumo cinco. Sin $p_2$ pesa a lo sumo tres.
   Entonces $g_2\le3\le g_1+2$, pues $g_1\ge1$.
   El resto de la corrección está bien. En el caso sin rectas pesadas, $\ell^*\cap U$ nunca es vacío.
   En efecto, cada unidad está en una recta con $p^*$.
   Detalle de redacción: «Mantengamos las hipótesis sobre $U$» choca con «Exigimos que $U$ tenga rango tres». El enunciado real pide rango tres.
2. **U4, hipótesis redundante.** Si $D$ es colineal y $t\ge2$, ninguna unidad está en la recta de $D$.
   Esa recta pesaría al menos $2t+1\ge5$. Así «$u_1$ fuera de la recta de $D$» es automático.
   Además la hipótesis de masa obliga a cada recta por una unidad a tener a lo sumo un doble.
3. **Corolario U4-bosque: vale la recíproca.** Supongamos que ninguna recta tiene cuatro unidades.
   Si $\Gamma$ tiene un ciclo, el último vértice del ciclo tiene dos vecinos anteriores en todo orden.
   Esos vecinos dan dos rectas distintas de traza tres. Entonces ningún orden cumple U4.
   Conclusión: sin rectas de cuatro unidades, U4 equivale a «$\Gamma$ es un bosque».
   Dato: 21 casos no bosque, 0 con orden válido (`u4_extra.log`).
   El corolario no repite «al menos dos dobles». Con $t\le1$ valen los resultados externos.
4. **U4, orden.** Un orden válido existe si y sólo si la eliminación inversa codiciosa termina.
   Quitar unidades sólo baja las trazas. Usé ese criterio para generar órdenes al azar.
5. **Proposición 9.1.** Rehíce cada igualdad. Valen $\binom w2=2\tau(w)+\lfloor w/2\rfloor$ y el conteo de pares.
   La fórmula de $y_c$ resuelve el sistema del lema 7.1 y se anula para $c\ge w_{\max}-1$.
   La frase «las partes de tamaño mayor que la masa máxima no existen» sobra: basta $y_c\ge0$ y $\Lambda=0$.
   Observación empírica: en 1.439 casos chicos, existe pila toda gruesa **si y sólo si** $\sigma=0$.
   La suficiencia no está enunciada ni probada.
6. **Proposición 9.2, hipótesis implícitas.** La construcción exige más de lo enunciado:
   cada piso grueso $j$ cumple $n-2j=(\text{partes uno})+2v_j$ con al menos dos partes;
   las partes uno totales no superan las rectas secundarias de masa tres;
   las $v_j$ totales no superan las de masa cuatro. Conviene escribirlo en el enunciado.
   Falta también $J'\ge1$ (o tratar $J'=0$ aparte).
7. **Proposición 9.2, detalle pendiente.** La reducción a hipótesis numéricas es correcta.
   La hipótesis de vida reemplaza a (1) en el lema 3: si $c\ge\beta'_i$, entonces $c+(i+1)\binom c2\ge\beta'_i+(i+1)\binom{\beta'_i}2>R'_i-k'$.
   El presupuesto reemplaza a (2) en el lema 2. $K\ge J'+2$ y $J'<k'$ cubren el resto de los lemas 2, 3 y la sección 4.
   El anidamiento grueso-grueso y grueso-fino sale de la regla de cortes. Lo comprobé.
   El autor marca la falta de reescritura línea por línea. Con esa reescritura queda probado.
   Comprobé numéricamente $b_{\text{res}}=b'+\sum_j(v_j-1)$ en 2.482 configuraciones, sin excepción.
8. **Alcance de G.** Confirmo que G es débil: 30 de 827 perfiles con $b'<0$ (semilla propia).
9. **Conjetura P12.** Es una conjetura. La evidencia citada es de MILP del autor.
   Mi búsqueda exacta con espesores libres resultó lenta para $n\ge10$ y no la completé.
   No hallé contraejemplo. No reproduje la evidencia.
10. **Lema 10.0 y Teorema 10.1.** Rehíce la prueba. La primera ronda paga $1,\dots,q_1$ porque $R_i$ no crece.
    El primer ladrillo mide al menos $1+q_1$ en todo piso $s\le k$ y nunca pierde el primer lugar.
    La dilatación de una escalera de pesos $b c_i$ es la escalera dilatada. La inclusión se conserva y se refleja.
    La holgura encaja exacta: el lema 2.1 con $s=q_1+2$ pide $x+z\le|S'|-3-q_1$, que es la cota del lema 10.0.
    Pide también $z\le|S'|-g-1$, que sale de $g\le K'$. Con $b=1$ el argumento es el mismo.
11. **Corolario 10.2, caso borde.** $S(2,2,3)$ (el triángulo) tiene tres bloques y $S'$ de rango dos.
    El teorema 10.1 no aplica. El caso es trivial: el ideal es una caja. Conviene excluirlo o mencionarlo.
    El resto es correcto: Fisher da $r\ge\kappa$ y $R_i\ge\beta-r-1\ge k'$ para $i\le\kappa-2$.
    No verifiqué la lista de «Novedad» (C3, C4 y otros resultados).
12. **Cota $q_1+3$: suficiente, no necesaria, pero no mejorable en general.**
    Con la segunda recta más larga por $x$ de $q_1+4$ puntos, la receta falló en 37 de 514 casos (20 órdenes al azar cada uno).
    Ejemplo en `sec10_cota.log`: subconjunto de 30 puntos de PG(2,7), $a=3$, $b=2$, $q_1=3$, tres rectas de 7 puntos por $x$.
    Con exceso 2 y 3, la receta todavía funcionó en 173 y 56 casos. La falla es de la receta, no de $h$.
13. **Proposición 10.3.** La prueba es correcta. Usa $h=\lfloor H/2\rfloor$, una extensión de la definición de 9.1. Conviene decirlo.
14. **Hipótesis necesarias para las recetas.** Fuera de las hipótesis, las recetas casi siempre fallan:
    - U4 sin orden válido: 18 de 18 fallas. Con una recta de masa cinco por una unidad: 125 de 125 fallas.
    - D6 sin la condición de arranque: 290 de 301 fallas. Con dos rectas pesadas por un doble: 1.408 de 1.558 fallas.

## 3. Cómputo propio

Ningún programa importa código del material. El catálogo se lee sólo como datos.
Toda verificación usa `r2_nucleo.verificar`: cierre por divisores, pureza y función de Hilbert grado por grado.

| Control | Programa | Resultado |
|---|---|---|
| $h$ por fórmula contra $h$ por definición | `r2_test_nucleo.py` | 117 geometrías, 0 diferencias |
| D′ propio (secciones 2 y 4 del informe) | `r2_test_nucleo.py` | 610 espacios simples, 0 fallas |
| U4, catálogo de 4 a 8 puntos, todos los pesos | `r2_U4.py catalogo` | 4.198 ideales, 0 fallas; 1.704 con base 3; 1.344 fuera de U |
| U4, PG(2,q) al azar y $D$ colineal | `r2_U4.py azar`, `colineal` | 601 ideales, 0 fallas |
| Corolario U4-bosque | `r2_U4_extra.py` | 234 bosques, 234 órdenes BFS válidos, 234 ideales correctos |
| D6 corregido | `r2_D6.py` | 1.695 ideales, 0 fallas; 222 con $G_1$ vacío; 900 con recta {doble, tres unidades} |
| Proposición 9.1, identidad | `r2_sigma.py` | 15.789 espacios de 10 a 14 puntos, 0 fallas |
| Proposición 9.1, búsqueda exacta toda gruesa | `r2_sigma.py` | $\sigma\ne0$: 1.040 sin pila; $\sigma=0$: 399 con pila verificada |
| Proposición 9.2 | `r2_sigma.py` | 1.334 configuraciones con hipótesis, 1.334 ideales correctos |
| Proposición 10.3 | `r2_sigma.py` | 30.000 espacios de 10 a 14 puntos, $\sigma_{\min}=0$ |
| Teorema 10.1, Steiner | `r2_sec10.py` | PG(2,q) $q=3,4,5,7$; AG(2,q) $q=3,4,5,7$; STS(13); STS(15); 50 ideales, 0 fallas, $n$ hasta 113 |
| Teorema 10.1, al azar | `r2_sec10.py` | 595 ideales con hipótesis, 0 fallas; $a\in\{1,2,3\}$, $b\in\{1,2,3\}$ |
| Cota $q_1+3$ | `r2_sec10_cota.py` | dentro: 696 de 696; exceso 1: 477 de 514 |

Programas:

- `r2_nucleo.py`: geometrías, $h$, verificador, escaleras, pilas, dilatación, D′ propio.
- `r2_insercion.py`: inserción del Teorema I con control de (a), (b) y (c).
- `r2_U4.py`, `r2_U4_extra.py`: U4, corolario, necesidad de hipótesis.
- `r2_D6.py`: D6 corregido y necesidad del arranque.
- `r2_pilas.py`: búsqueda exacta de PVE, $\sigma$, $b'$ y construcción G.
- `r2_sigma.py`: proposiciones 9.1, 9.2 y 10.3.
- `r2_sec10.py`, `r2_sec10_cota.py`: lema 10.0, teorema 10.1, corolario 10.2 y la cota.
- Registros: `nucleo.log`, `u4_catalogo.log`, `u4_extra.log`, `d6.log`, `sigma.log`, `sec10.log`, `sec10_cota.log`.

U4 azar y colineal: `u4_azar.log`.

## 4. Segunda pasada

Material: D6 (sección 5), proposición 9.2 con el lema 9.2′, corolario 10.2 y sección 11.

### 4.1. Veredictos

| Resultado | Veredicto |
|---|---|
| D6 corregido | probado |
| Lema 9.2′ | probado |
| Proposición 9.2 con (G1) y (G2) | probado |
| Corolario 10.2 sin el triángulo | probado |
| Lema 10.0′ | probado |
| Teorema 10.1′ con (★) | probado |

### 4.2. Observaciones

15. **D6.** El paso $j=2$ usa ahora $g_2\le3\le g_1+2$. El enunciado pide $U$ de rango tres. Cierra la observación 1.
16. **Lema 9.2′.** Rehíce los cinco pasos.
    - La identidad $\binom m2-1=2(m-2)+\sum_{i\ge2}(m-1-i)^+$ vale. Las rectas de masa dos aportan cero.
    - Lema 3: si $R_i\le k$, el nivel $i$ se anula en la primera ronda. Si $R_i>k$, (H2) da $c<\beta_i$.
    - Lema 2: (H1) da «ninguna fila libre mide $k$». (H3) reemplaza a (2). $\nu_1>0$ pesa al menos dos.
    - Proposición 4 y sección 4: no usan geometría.
    - Detalle menor: el caso $J=0$ dice «al menos $K\ge3$ partes». Basta $K\ge2$.
17. **Proposición 9.2.** (G1) y (G2) cubren la observación 6. Los casos $k'=0$ y $J'=0$ quedan tratados.
    Cómputo (`r2_G2.py`, `G2.log`): 5.078 configuraciones con hipótesis y 5.078 ideales correctos.
    Son 5.004 con $J'\ge1$, 72 con $J'=0$ y 2 con $k'=0$. D′ construyó la pila fina en todas.
18. **Corolario 10.2.** El triángulo queda excluido. Cierra la observación 11.
19. **Lema 10.0′.** La primera cadena es $(k,\dots,k,R_{q_1+1},\dots,R_J)$. Su ladrillo mide $\varphi(s)$ y conserva el primer lugar.
    Comprobé $f_s\ge\varphi(s)$ en los 1.500 espacios de la medición.
20. **Teorema 10.1′.** La prueba es correcta.
    - La celda $(X,Z)$ cumple $X\le|S'|-Z-2-\varphi(Z+1)$. Su ventana contiene $[Z+1,Z+1+\varphi(Z+1)]$.
    - $Z\le k'-1\le c_r-1$ sale de $g\le K'$.
    - El teorema 10.1 es un caso particular: $\varphi\ge1+q_1$ y los saltos miden a lo sumo $q_1+2$.
21. **(★) es exacta para esta receta.** Para $Z<k'$, la fila $Z$ de la sección llega a $X=|S'|-Z-2-\varphi(Z+1)$.
    Esa celda tiene ventana exacta $[Z+1,Z+1+\varphi(Z+1)]$. Entonces, con un orden fijo de los grupos, (★) equivale a que la sección quepa.
    La receta sólo puede mejorar con otro orden de los ladrillos de D′ o con otro grupo designado.
22. **Los 37 casos con exceso uno.** Repetí el muestreo de `r2_sec10_cota.py` con la misma semilla (`r2_sec11.py`, `sec11.log`).
    Busqué (★) sobre todos los órdenes de los grupos no designados.
    - (★) vale en **3 de los 37**. Con el orden de (★), los 3 ideales son correctos.
    - En esos 3, la receta había fallado sólo por los 20 órdenes al azar.
    - En los otros 34, ningún orden cumple (★). Por la observación 21, la receta falla con todo orden.
    - El autor revisó tres fallas impresas en `sec10_cota.log`. Sólo una tiene exceso uno. Las otras dos tienen exceso dos y tres.
23. **Ataque a 10.1′.** Sobre los 1.500 casos de la medición:
    - dentro de 10.1: (★) vale en 696 de 696;
    - fuera de 10.1 (exceso 1 a 3): (★) vale en 711 de 804, con 711 ideales correctos.
    En la muestra, (★) vale con algún orden si y sólo si algún orden de la receta funciona. Cero fallas dentro de (★).

Programas nuevos: `r2_sec11.py`, `r2_G2.py`. Registros nuevos: `sec11.log`, `G2.log`.
