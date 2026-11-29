# Revisión adversarial: dos capas (copia congelada del 29 de noviembre)

Objeto: `revision/continuacion/dos-capas-29/RESULTADO_congelado.md`.
Revisor: un agente de IA, solo. No usé el código del autor para decidir veredictos. Tampoco lo ejecuté.
Todo control usa programas propios de esta carpeta. El vector $h$ sale de una fórmula propia, validada por fuerza bruta.

## Tabla de veredictos

| Enunciado | Veredicto | Depende de |
|---|---|---|
| Lema A | Probado | nada |
| Lema M | Probado | nada |
| Teorema C | Probado | Lema 7.1 de `PU`, Lema 1 de `EST` |
| Proposición V1 | Probado salvo detalles (D1) | Lema 9.2′ de `PU` |
| Proposición V1.1 | Probado | Proposición V1 |
| Observación de la sección 5 (fórmula de $b^v$) | Probado (control numérico) | Proposición 9.1 de `PU` |
| Teorema V (corrección condicional) | Probado salvo detalles (D2) | Lema M, Lema V2, Lema 7.1 |
| Lema V2 | Probado | nada |
| Teorema W (a) | Probado | Proposición 4 de `INF`, Lema σ0 de `MA`, Proposición 9.1 de `PU` |
| Teorema W (b) | Probado salvo detalles (D3) | además, Lema 9.2′ de `PU` |
| Corolario W.1 | Probado | Teorema W, Corolario H.2 de `MA` |
| Proposición X | Probado | Proposición DC1, Lema V2, Lema M |
| Corolario X.1 | Probado | Proposición X |
| Proposición DC1 | Probado | Lema B de `DG`, Proposición 9.1 de `PU`, Lema σ0 de `MA` |

No hallé ningún paso falso. No hallé contraejemplos.
Los detalles D1 a D3 son de redacción o de dependencia. Ninguno cambia un enunciado.

## Controles propios (resumen)

| Enunciado | Programa | Resultado |
|---|---|---|
| Fórmula de $h$ | `rev_base.py` | igual a la fuerza bruta en 45 geometrías con $n\le12$ |
| Lema A | `rev_lemas_am.py` | exhaustivo $W\le10$: 86.360 pares, 0 fallas |
| Lema M | `rev_lemas_am.py` | 152.497 sistemas al azar, 0 fallas. Con borrado al azar en $\mathcal U$ fallan 851 de 15.123: la hipótesis "de más a la derecha" es necesaria |
| Teorema C | `rev_c.py` | 37.891 sistemas al azar con (S1), (S2); 15.777 con nacimientos. Armado de la prueba: ventanas, dos partes y la identidad (S3) ↔ conteo por piso, 0 fallas |
| Proposición V1 | `rev_v1.py` | 14.613 perfiles con (V-a), (V-b): D′ propio termina con las tres propiedades |
| Proposición V1.1 | `rev_v1.py` | 4.760 perfiles con unidades en $L_0$ máxima y $J_f\ge1$: (V-a) y (V-b) valen en todos |
| Observación sección 5 | `rev_v1.py` | 29.382 perfiles, identidad exacta |
| Lema 9.2′ (dependencia) | `rev_92.py` | 13.845 perfiles numéricos con (H1) a (H3); 1.511 con (H3) a distancia $\le2$ de la cota. D′ propio nunca falla |
| Teorema W (b), cota justa $u_0=7\lvert D\rvert+4$ | `rev_w_run.py`, `rev_w_pg.py` | catálogo 9 puntos: 800 de 800; catálogo 10: 294 de 294; $\mathrm{PG}(2,q)$, $q=3,5,7$: 95 de 95, con 64 casos $x\ge9$ |
| Teorema W (a), cota justa $u_0=4\lvert D\rvert+1$ | `rev_w_run.py` | 300 de 300 (252 con ladrillos) |
| Proposición X, umbral justo | `rev_x.py` | catálogo 8 y 10: 460 de 460; 455 con unidades exteriores; 343 con ladrillos |

Cada "sí" de W y X es la pila que describe la prueba, armada por mi código.
Se verificaron: totales, dos partes por piso, ventanas, cierre, pureza y función de Hilbert contra $h$.
El marcado del Lema V2 se probó con dos estrategias: llenar mesetas cortas primero (fuerza marcas abajo) y al azar.

## Revisión paso a paso

### Lema A
Probado. La elección $m(l'')\in\{l'',l''+1\}$ cumple $1\le m\le W-2$ y las dos ventanas finas. Revisé los extremos $l''=1$ y $l''=W-3$.

### Lema M
Probado. El caso 2 es el único delicado. Revisé tres puntos.
- Un corte de $\mathcal Q$ que no es corte de $\pi$ es el extremo izquierdo de una celda. Si $|P|=\delta_P$, la primera celda empieza en $u_i$, que es corte de $\pi$ o cero.
- Como $R\in\mathcal U$ sobrevive, todo borrado está a su derecha. Entonces $D=0$.
- Si $P_i$ es la última parte, sus celdas son los últimos elementos de $\mathcal U$ y se borran. Esto usa $\delta_i\le\tau$.
El resto, de tamaño uno, de una parte que pierde todo menos una celda no está obligado a estar en $\mathcal U$. La prueba no lo necesita.

### Teorema C
Probado. Revisé:
- (S1) en $s+1$ da al menos $\tau_{s+1}$ celdas libres tras las pérdidas. Las corridas reservadas cuentan con $b_B(s+1)=b_B(\beta)$.
- (S2) es exactamente "al menos dos partes": partes $=W_s-\sum_{\text{vivos}}(b_B(s)-1)$.
- (S3): $B$ mide $\ge i+1$ en los pisos $\beta,\dots,\ell_i$. La suma desde $c$ de (7.1) es $\Phi_c$. Restar da (7.1).
- Las celdas reservadas quedan fuera de $\mathcal U$ y nunca se borran. El Lema M lo permite.

### Proposición V1 — detalle D1
La reducción al Lema 9.2′ es correcta. Revisé (H1), (H2) y (H3).
En (H2), el exceso $a(v-1)\le2\binom v2$ usa $a\le2$; vale. El paso a enteros es correcto. El caso $f=2$ usa $g=\lfloor H/2\rfloor-1$; vale.
**D1.** El enunciado afirma tres propiedades de las cadenas: decrecen salvo empates en $g$, el nivel $i$ suma $R^v_i$, cada etiqueta tiene fila propia.
El enunciado del Lema 9.2′ sólo afirma "pisos anidados" y la suma de partes. Las tres propiedades salen de su prueba, que sigue la Proposición 4 de `INF`. Conviene citarlo así.
Además el Lema 9.2′ pide masas $\ge3$. Hay que decir que se descartan las rectas con $p_L\le2$. No cambian $R^v_i$ ni $b^v$.
La dependencia del Lema 9.2′ sigue sin revisión externa. Mi ataque numérico (`rev_92.py`) no lo quebró.

### Proposición V1.1
Probado. Revisé los tres casos.
- La cuenta $b^v=\lfloor u_0/2\rfloor x+\ell_2$ sale de $\sum\binom{d_L}2=\binom x2+a_0x$.
- Las rectas de pares (doble de $L_0\setminus L_1$, doble de $L_1\setminus L_0$) son distintas entre sí y de $L_0$, $L_1$.
- El caso $u_0\le1$ usa De Bruijn–Erdős en $S|D$; $D$ tiene rango tres porque $a_0\ge3$ y $L_1$ tiene dobles fuera de $L_0$.
Las desigualdades finales tienen margen cuadrático.

### Teorema V y Lema V2 — detalle D2
El conteo es correcto. Rehíce $y_{2c}=E_c$, $y_{2c+1}=O_c$, las dos ecuaciones del paso 4 y $y_1=O_0-x_2+x_3-x_4$ por área.
El recorte cambia $\Lambda$ sólo en $l=w$. Lo paga la parte fina $w-1$. Esto vale también si $w-1\le4$.
Las pérdidas por marcas están en $[0,2]$: el prefijo da pérdida $\le1$ en una meseta, y la regla de continuación da $\varepsilon'\ge\varepsilon$ en una caída. El Lema V2 es correcto: las marcas forzadas en el tamaño $c$ son a lo sumo $O_{c+1}\le O_c$.
**D2.** El teorema es condicional. Su contenido depende de pasos descritos sin precisión: el orden de ladrillos, la rodadura y la forma de los bolsillos (paso 3), y la búsqueda del paso 5.
Las ventanas de los pisos finos y de la interfaz no se prueban: las garantiza el chequeo del paso 5.
La prueba no dice por qué cada piso tiene dos partes. Vale porque toda parte mide menos que $W_s$: los ladrillos miden a lo sumo $2\max p_L-1\le K-1$, y las partes recortadas $w-1<K$.
Con esas precisiones el enunciado es correcto. Como teorema dice poco: equivale a "las salidas verificadas son correctas".

### Teorema W — detalle D3
Revisé cada paso de la prueba.
- Paso 1: (H1) a (H3) del Lema 9.2′ para $(K^*+x,K^*,\{d_L\})$. $b'=tx+\ell_2$ es correcto. $Jx-\lfloor x/2\rfloor\ge(J-\frac12)(J+1)$ usa $x\ge J+1$ y $J\ge1$.
- Encaje: $\sum_Bc_B(j)\le K^*+x-j$ y $r\le(K^*+x-1)/2$ salen de la tercera propiedad de D′.
- Cola del piso 1: $W_1-\sum T_B(1)\ge u_0-2t-r$. Cae a lo sumo dos por piso.
- Forzadas: $F_3\le O_2\le O_1$ y $F_2\le E_2\le E_1$. Correcto: un tres forzado exige la última incidencia marcada, y por prefijo toda la meseta.
- $O_1+E_1=\ell_2\le\binom x2+a_0x$. El álgebra final da $u_0\ge2{,}5t+3{,}5a_0+4x+1$, y con $t\le x+1$ basta $7|D|+4$. En (a) basta $4|D|+1$.
- El conteo de unos usa $\sum_jW_j=\sum\tau(w_L)$, que es la identidad de la Proposición 9.1 con $\sigma=0$.
**D3.** La parte (b) depende del Lema 9.2′, como dice el texto. La parte (a) usa la Proposición 4 de `INF` sobre $S|D$. Esa proposición pide $L_0\cap D$ de tamaño máximo en $S|D$, que es la hipótesis $a_0\ge d_L$.
La cota no es justa: en mis controles la pila de la prueba siempre sobró con $u_0=7|D|+4$. No busqué la cota mínima.
El texto dice que las $t$ filas nuevas son "pares de unidades". Es sólo contabilidad de área. La prueba sólo usa $2t\le u_0$ dentro de la cuenta de la cola. Conviene decirlo.

### Corolario W.1
Probado. El Teorema W da una PVE toda gruesa de $N_0$ que termina en $L_0$. Eso es lo que pide el Corolario H.2 de `MA`, ya revisado.

### Proposición X y Corolario X.1
Probado. Revisé:
- Las cadenas llenas: la cadena $t$ recibe $x$ mientras $\lfloor R_i/x\rfloor\ge t$ y después restos estrictamente decrecientes. No hay huecos. Las caídas de tamaño fino son de uno, salvo en el piso $x$.
- La suma del piso 1 es $\rho$. Hay a lo sumo $\rho/2$ cadenas.
- Los pisos finos tienen partes $\le2$. Toda composición de arriba es alcanzable (Lema M con partes $\le\tau+1$).
- El conteo: $x_2=B$, $y_1=O_0-B$; (7.1) en $c=2$ cierra.
- X.1: $\rho\le M^4/4+M$, $\Lambda_4/x\le M^2/2+a_0$ y $B\le a_0M+M^4/2$. Rehíce las tres cotas. La suma cabe en $2M^4+5a_0M+9$ para todo $M\ge1$.

### Proposición DC1
Probado. $A_T=T(N_0)$ es la identidad de la Proposición 9.1 para $N_0$, con $\sigma(N_0)=0$; no requiere que exista una pila.
$\tau(w)-\tau(w-1)=\lfloor(w-1)/2\rfloor$ telescopa. Las rectas de $N$ que en $N_0$ quedan con un punto o ninguno dan $\tau=0$. Por eso la fórmula las admite.
El área fina $\sum_L\sum_i(b_L+i)$ es la de la pila real, porque las rectas por $z_s$ parten el resto.
El Lema B de `DG` usa $\lceil(c-1)/2\rceil$. Es igual a $\lfloor c/2\rfloor$ para todo $c\ge1$.

## Fuera del alcance pedido
No revisé las afirmaciones "Falso" ni la evidencia de las secciones 8 a 11. Tampoco los programas del autor.

## Programas del revisor
Todos en `revision/continuacion/dos-capas-29/`. Son de un solo hilo y corren en menos de tres minutos.

| Programa | Qué hace |
|---|---|
| `rev_base.py` | geometría ponderada, $h$ por fórmula y por fuerza bruta, verificador de PVE (ventanas, cierre, pureza, Hilbert) |
| `rev_lemas_am.py` | Lema A exhaustivo; Lema M al azar; necesidad del borrado a la derecha |
| `rev_c.py` | Teorema C: sistemas al azar, armado de la prueba, identidad de conteo |
| `rev_dprima.py` | D′ comprimido de `INF`, sección 2, y control de sus tres propiedades |
| `rev_92.py` | ataque numérico al Lema 9.2′ |
| `rev_v1.py` | Proposiciones V1, V1.1 y Observación de la sección 5 |
| `rev_w.py` | pila de la prueba de W y X: marcas (Lema V2), forzadas, colas |
| `rev_w_run.py` | Teorema W (a) y (b) sobre los catálogos, cota justa |
| `rev_w_pg.py` | Teorema W (b) en subconjuntos de $\mathrm{PG}(2,q)$, $x\ge9$ |
| `rev_x.py` | Proposición X con umbral justo |

Registros: `rev_w_10b.log`, `rev_w_9a.log`, `rev_x_10.log`, `rev_w_pg3.log`, `rev_w_pg5.log`, `rev_w_pg7.log`. Los otros resultados están en las tablas de arriba.
`rev_lote1.sh` y `rev_lote1.log` son un lote que cancelé en la cola. No contienen resultados.
