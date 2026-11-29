# Revisión adversaria: D′ grueso, tercera ronda (sección 10)

Material: `avances-2026-11-28/dprima-grueso/RESULTADO.md`, sección 10.
Fecha: 29 de noviembre de 2026.
Las rutas son relativas a esta carpeta.
Todos los programas son propios. `geo.py` y `pve.py` vienen de la revisión anterior (`../dprima-grueso`), no del autor.
`dp2.py` es un D′ propio, escrito desde el informe del 27-11, secciones 2 y 4.
Sólo `cmp_autor.py` y `t_contra102.py` leen el D′ del autor, para comparar.

## 1. Veredictos

| Resultado | Veredicto |
|---|---|
| Proposición 10.1 | probado |
| Conjetura 10.2 (colas) | **falso** (obs. 6 a 9) |
| Lema 10.4 | probado |
| Teorema 10.5 | probado; su hipótesis $u_0\ge\max_j\min(r_j,r_{j-1})$ y la de etiquetas se calculan caso por caso |
| Lema 10.6 (migración) | **falso** tal como está (obs. 13) |
| Teorema 10.7 (criterio G0-C) | probado como criterio, salvo detalles (obs. 14 a 16; corregidos) |
| Teorema 10.8 | probado; la hipótesis de etiquetas distintas se calcula caso por caso |
| Conjetura 10.9 (pérdida) | no probado (conjetura; sin contraejemplo); probado con etiquetas distintas |
| Versiones falsas de 10.2 (sección 10.2) | probado (falsas); testigos reproducidos |
| «Condición de colas del Teorema 9.1 siempre: abierto» | **falso** con D′ (obs. 8) |

Hallazgo principal: hay $N$ reales con las hipótesis del Teorema 9.1 donde su criterio de colas falla.
El Teorema 10.7 sí construye la pila en esas $N$. Stanley no queda en duda.

## 2. Observaciones

### Proposición 10.1

1. Las tres cotas valen. $E\le B$ es (6.2): su prueba sólo usa que cada secante tiene dos puntos de $X$.
   $E\le C$: las secantes de una unidad son pares disjuntos de $X$.
   $E\le b^{2}_{\mathrm{ext}}$: la traza de una secante es $\{y,y'\}$ y no corta $L_0'$, porque la secante corta $L_0$ en la unidad.
   Control: 0 fallas en 435.181 $N$ del catálogo (5 a 10 puntos) y 10.000 al azar (`teo_*.log`).

### Lema 10.4 y Teorema 10.5

2. **Lema 10.4.** Correcto. (1) es la cuenta de casilleros de la sección 4. (2) usa que las etiquetas de una cadena decrecen.
   (3) y (4) dependen de la regla de orden y de quitar unidades del medio. Lo dice el texto.
   Control: (1) en 15.118 pilas del catálogo; (4) en 15.025 con etiquetas distintas. 0 fallas.
3. **Teorema 10.5.** La prueba es correcta.
   - $\sum_jU_j=b$ es $t_1$ de la sección 4 del informe.
   - Las subidas de $r$ ocurren en pasos $j<x$ con disolución. Cada una sube uno. Son a lo sumo $x-1$.
   - $b_{\mathrm{mid}}\ge K'\lceil x/(K'-1)\rceil$: cada recta por $p\in L_0'$ tiene a lo sumo $K'-1$ puntos de $X$.
   Así $A\ge b_{\mathrm{ext}}+1>E$.
4. **Qué es teorema y qué es cálculo.** Es teorema la implicación. Las hipótesis «etiquetas menores que $x$ distintas» y «$u_0\ge\max_j\min(r_j,r_{j-1})$» miran D′. Se comprueban corriendo D′.
5. **Control** (`t_teo.py`). Ideal propio, verificado contra $h$: 210 del catálogo y 664 al azar. Todos correctos.
   También medí $A\ge b_{\mathrm{ext}}+1$ en cada caso: 0 fallas.

### Conjetura 10.2: falsa

6. **Contraejemplo** (`t_contra102.py`). $S'$ es la red de 7 clases paralelas de $\mathrm{AG}(2,7)$.
   Las rectas son las 48 rectas afines de 7 direcciones. Los 147 pares restantes son rectas de dos puntos.
   $m=49$, $L_0'$ cualquier recta de 7 puntos, $x=42$, $b_{\mathrm{ext}}=111$.
   D′ da $r_1,\dots,r_{42}=17,16,15,14,13,12,12,11,\dots$. Con $u_0=4$: $A=83<84=C$. Con $u_0=5$: $A=101<105$.
   Pasa igual con las 8 combinaciones de reglas (obs. 10) y con el D′ del autor.
7. **Barrido de redes** (`t_redes.py`). La falla es una familia, no un caso aislado.
   Con $q=8$ fallan $r=7,8$. Con $q=9$ fallan $r=7,8,9$. Con $q=11$ fallan $r=9,10,11$, con déficit hasta 177.
   La red completa $\mathrm{AG}(2,q)$ pasa en todos.
8. **N reales** (`t_contra91.py`, `t_redesN.py`). La falla de 10.2 llega al Teorema 9.1.
   Sobre la red agrego $u_0$ unidades a $L_0'$. Cada unidad recibe un factor perfecto de $K_{q-1}$ en cada recta de una clase faltante.
   Esas son sus secantes de masa 5. Así $E=u_0(x/2)$, el valor de $C$. Valen todas las hipótesis del Teorema 9.1.
   | $q$, $r$, $u_0$ | $n$ | $E$ | criterio 9.1 | criterio 10.7 | ideal de 10.7 |
   |---|---|---|---|---|---|
   | 7, 7, 4 | 102 | 84 | 83 | sí | correcto |
   | 7, 7, 5 | 103 | 105 | 101 | sí | correcto |
   | 9, 9, 7 | 169 | 252 | 189 | sí | correcto |
   | 9, 8, 14 | 176 | 504 | 453 | sí | no armado |
   | 11, 10, 18 | 260 | 990 | 813 | sí | no armado |
   Conclusión: la condición de colas del Teorema 9.1 no vale siempre con D′. La fila «Abierto. Reducido a 10.2» es falsa.
   No probé otras pilas finas. La revisión anterior mostró que otras pilas finas suelen dar colas peores.
9. **Subconjuntos inducidos de planos** (`t_grandes.py`). En $\mathrm{PG}(2,8)$ y $\mathrm{PG}(2,9)$, de 20 a 60 puntos, 10.2 falla 220 veces en 5.819 espacios.
   El menor tiene 37 puntos, $u_0=1$, $A=14<15$. Ahí el objetivo usa $b_{\mathrm{ext}}$ grande con $b^{2}_{\mathrm{ext}}$ chico.
   Con $b^{2}_{\mathrm{ext}}$ en lugar de $b_{\mathrm{ext}}$ esos casos pasan. Las redes de la obs. 6 fallan en las dos versiones.
   Levanté el de 37 puntos a una $N$ (`t_levantar.py`): $E=1$ y el criterio 9.1 vale. No contradice al 9.1.
10. **Dentro del rango pedido no hay falla.** Probé 8 combinaciones: D′ literal o con recorte de niveles nulos, con y sin regla 10.3, unidad quitada primera o última del medio.
    - Catálogo de 4 a 10 puntos, toda recta máxima: 161.576 casos, 0 fallas. Coincide con el conteo del autor.
    - Espacios simples al azar de 11 a 16 puntos, mitad abstractos y mitad de $\mathrm{PG}(2,q)$, $q\le9$: 17.728 espacios, 182.749 casos, 0 fallas.
    - Planos de orden 4, 5 y 7: plano completo, plano afín, plano menos hasta $2q+1$ puntos, subconjuntos de 11 a 16 puntos y uniones de rectas: 5.215 espacios, 69.209 casos, 0 fallas.
    - Redes y grillas: 1.773 espacios, 0 fallas salvo las de la obs. 6.
    Las 8 combinaciones dieron siempre los mismos números. Las cadenas de D′ ya salen ordenadas por primera etiqueta en 34.524 corridas. La regla 10.3 no cambia nada.
    Las variantes «literal» y «recorte» de D′ coincidieron siempre.

### Versiones falsas de 10.2

11. Reproduje todos los testigos con D′ propio (`t_testigos.py`, `conj_*.log`).
    - $\Psi$: el testigo de 27 puntos de `colas_psi.log` da $A=19<20$ con $u_0=2$ y $A=27<28$ con $u_0=3$.
    - Sin $b_{\mathrm{ext}}$: Fano, $L_0'=\{0,1,6\}$, $u_0=3$, $A=5<6$.
    - Sin $C$: el mismo testigo de 27 puntos falla. Hay 689 fallas en 11 a 16 puntos.
    - Por niveles: testigo de 7 puntos, rectas $\{2,5,6\},\{3,4,6\}$, $L_0'=\{2,5,6\}$. Falla sólo en $t=x+1=5$.
      Es un testigo degenerado: con $t>\max_jv_j$ el lado izquierdo es cero.
    - Por piso: $r_j<x-j$ en el 14 % de los pisos del catálogo de 10 puntos. `colas_medir.log` da 17 %. Corregido.
      $\min(r_j,r_{j-1})<\lfloor (x-j)/2\rfloor$ aparece en 2.441 de 55.667 pisos al azar.
12. Los conteos «256 fallas» (sin $C$) y «1.929 de 3.000» no tienen registro guardado. No los pude cotejar. Las fallas existen.

### Lema 10.6: falso

13. **Contraejemplo** (`t_migra.py`, `migra.log`). Un paso fino con tres perdedores: piso $j$ igual a $(3,3,3,1)$.
    La sección 4 da $(2,1,2,1,2,1)$. Correr la primera unidad hasta justo antes del último perdedor da $(2,2,1,1,2,1)$.
    El corte 4 no tiene corte viejo en $\{4,5\}$: los viejos son 3, 6 y 9.
    Pasa en pilas reales de D′: 20 de 40 intentos con tres perdedores fallan. Ejemplo con $m=30$ en `migra.log`.
    Causa: la prueba dice que los cortes saltados «no tenían otro corrimiento». Falla si salta el corte interno de otro perdedor no final: ese corte ya bajó uno.
    Versión correcta: vale si entre la unidad y el punto de corrimiento no hay otro perdedor. Con dos perdedores, 0 fallas en 3.136 intentos.
    Si «hasta» incluye pasar al otro lado del último perdedor, falla aun con un perdedor.
    El lema no se usa en ninguna prueba. No afecta a 10.5, 10.7 ni 10.8.

### Teorema 10.7

14. **Prueba.** La revisé línea por línea. Es correcta como criterio.
    - Totales: $n=2|S^\circ|+\varepsilon$ y el piso $j$ suma $n-2j$.
    - Conteo: las partes $c\ge2$ de D′ van a rectas pares. Quedan tantas unidades como rectas pares. Los bloques dan $E$ treses y $u_0x-E$ unos.
    - Anidamiento: el bloque del piso $j+1$ empieza en $\ge 2T_j-2$ porque $c_{j+1}\le r^\circ_j$. Si $T_j=0$ todo el piso es cola. Si $r_j=0$ y $\varepsilon=0$, el caso $l'\ge2T_j-2$ no ocurre.
    - $a_0+t\ge2$ sale de la maximalidad, porque $x\ge2$.
    - El anidamiento sólo usa ventanas de la pila fina. Vale para cualquier PVE fina de $S^\circ$, no sólo para D′.
15. **Detalles corregidos.** Faltaba ver que cada piso tiene dos partes. Con $u_0=1$ el teorema contiene al 9.1, no es igual. Corregido en RESULTADO.md.
16. **Qué es teorema y qué es cálculo.** Es teorema: si existen $c_j$ y $s_j$, la lista realiza $H_N$. Su existencia se calcula corriendo D′ en $S^\circ$.
17. **Control** (`t_teo.py`, construcción y reparto por programa dinámico propios).
    - Catálogo de 5 a 10 puntos, hasta 64 conjuntos de unidades por recta: 34.157 instancias, 34.157 ideales correctos. 19.039 fuera del Teorema 9.1.
    - Al azar en $\mathrm{PG}(2,q)$, $q\le11$: 7.903 instancias, todas correctas.
    - Redes de la obs. 8: tres ideales correctos con $n=102$, 103 y 169.
    El criterio de 10.7 se cumplió en todas las instancias. Nunca faltaron $c_j$.
    Control negativo (`t_negativo.py`): al alterar una parte de la pila, el verificador rechaza 175 de 197.

### Teorema 10.8

18. **Prueba.** Correcta. $\sum_jv_j\ge b(S^\circ)-(x-1)\ge Z$ usa el Lema 10.4 en $S^\circ$.
    El reparto voraz da $\sum_j\lfloor (2c_j+\varepsilon)/3\rfloor\ge(2Z-2x)/3$, porque $\lfloor m/3\rfloor\ge(m-2)/3$.
    Eso es $\ge E$ si $E\le 2(t-1)x$. Con la Proposición 10.1 basta $t\ge3$.
19. **Control.** 14 del catálogo y 3.892 al azar. Reparto voraz de la prueba. Todos los ideales correctos.
    Ningún caso violó $\sum_jv_j\ge Z$ ni la capacidad de treses.

### Conjetura 10.9

20. Con etiquetas distintas es la cuenta de 10.5: probado.
    En general no hay prueba. Control propio, 8 combinaciones de reglas: 0 fallas en el catálogo, en 17.728 espacios de 11 a 16 puntos, en los planos de orden 4, 5 y 7, en redes y grillas, y en 42.060 $S^\circ$ de `t_teo.py`.
    En las redes que refutan 10.2 la pérdida es chica: 7 contra $x-1=41$.
    La conjetura sigue en pie. Con ella, el Teorema 10.8 vale sin la hipótesis de etiquetas.

## 3. Programas y registros

| Archivo | Contenido |
|---|---|
| `geo.py`, `pve.py` | de la revisión anterior: geometría, $h$ de $N^*$, ideal y verificador |
| `dp2.py` | D′ propio (dos variantes), pisos finos con reglas de orden, control de la pila fina |
| `cmp_autor.py` | D′ propio contra el del autor en el catálogo: 8.838 de 8.838 iguales |
| `t_teo.py`, `teo_*.log` | Proposición 10.1, Lema 10.4, Teoremas 10.5, 10.7 y 10.8, 10.9 en $S^\circ$ |
| `t_negativo.py` | control negativo del verificador |
| `t_conj.py`, `conj_*.log` | Conjeturas 10.2 y 10.9 y versiones falsas: catálogo, azar, planos, redes |
| `t_grandes.py`, `conj_grandes*.log` | subconjuntos grandes de planos |
| `t_contra102.py`, `t_redes.py`, `t_redesN.py`, `t_contra91.py`, `t_achicar.py`, `t_levantar.py` | contraejemplos a 10.2 y al criterio 9.1 |
| `t_testigos.py` | testigos de la sección 10.2 |
| `t_migra.py`, `migra.log` | Lema 10.6 |

El cómputo fue liviano: segundos o pocos minutos por corrida, un núcleo, fuera de la cola.
La cola tenía 25 trabajos adelante. No modifiqué programas del autor.
Cambios en RESULTADO.md: cinco notas marcadas «Corrección de la revisión» (obs. 10, 11 y 15, y el nombre «construcción 10.4»).
No corregí allí las falsedades de 10.2 y 10.6: no son de redacción. Quedan en este informe.
