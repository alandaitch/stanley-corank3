# Tres clases dobles con segunda recta de masa hasta ocho

**Teorema.** Tres puntos tienen peso dos. Todos los demás tienen peso uno.
Ordenemos las rectas por su masa, contando empates con multiplicidad.
Si la segunda masa es hasta ocho, el dual admite un ideal puro.
Las multiplicidades también pueden dilatarse por cualquier entero positivo.

Sea $V$ la cantidad de unitarios. Sean $K,J+2$ las dos primeras masas.
La masa total es $W=V+6$. Fijemos una recta principal $A$ de masa $K$.
Escribamos $k=W-K$, $e$ para las rectas sin dobles y $c$ para la colinealidad.
Así $c=1$ cuando los tres dobles son colineales. Las otras rectas son secundarias.
Para $3\le m\le J+2$, sea $n_m$ la cantidad de secundarias de masa $m$.

## Los casos que salen por incidencia

Cuando $J\le3$, todas las secundarias pesan hasta cinco.
Si $A$ es pura, aplicamos el [teorema de masa mixta seis](../geometry/FONDO_LIBRE_Y_MASA_SEIS.md).
Si $A$ contiene un doble $p$, elegimos ese centro.
Las rectas que evitan $p$ tienen hasta cinco unitarios.
Sobre cualquiera de ellas, quitar un doble deja masa hasta tres.
Aplica el [teorema del lápiz pesado](UN_LAPIZ_DE_RECTAS_PESADAS.md).

Si $e\le1$, existe un conjunto $S$ de hasta cuatro puntos que toca toda recta.
Tomamos los tres dobles y, si existe, un punto de la única pura.
Supongamos que alguna recta $L$ contiene al menos cinco puntos distintos.
Un punto exterior a $L\cup S$ determinaría cinco rectas hacia $L$.
Todas pasarían por ese punto exterior. Sus intersecciones con $S$ serían disjuntas.
Esto es imposible. Luego fuera de $L$ hay hasta cuatro puntos.
El [teorema de cuatro exteriores](../local/CUATRO_EXTERIORES.md) admite incluso pesos arbitrarios en este caso.
Si todas las rectas tienen hasta cuatro puntos, las mixtas pesan hasta seis.
Sólo puede exceder seis la recta con tres dobles y un unitario.
Es única y pesa siete. Aplica el [teorema de una séptuple por doble](../hall/UNA_SEPTUPLE_POR_DOBLE.md).
Este argumento con $e\le1$ cubre cualquier $J$.

Si $J=4$ y $K\le7$, a lo sumo $A$ pesa siete.
Aplica el mismo teorema de la séptuple.

## Lista finita y área exacta

Usamos la [reducción por prefijos](PREFIJOS_Y_PARES_TRES_DOBLES.md) y los [grados geométricos](GRADOS_EN_TRES_RECTAS.md).
Ambas pruebas recorren $a$, la cantidad de dobles sobre la principal elegida.
Para cada $(J,k,K,e,H)$ deben admitir el mismo $a$.
Aquí $H$ es la longitud de la mayor pura, o cero cuando $e=0$.
El [filtro por grados](grados_sin_dobles.py) guarda los valores admitidos en cuatro bits.
El [barrido por prefijos](rondas_con_grados.cpp) reutiliza esa máscara al probar el mismo $a$.
Tal conjunción conserva cualquier fallo geométrico posible.
La [tabla resultante](rondas_con_grados.log) contiene 10.856 quíntuplas, considerando todos los $J$.
El [control independiente de la conjunción](../geometry/rev_rondas_con_mascaras.py) reconstruyó exactamente esa tabla.
[Registro de las máscaras](../geometry/rev_mascaras_grados.log) · [Registro de la conjunción](../geometry/rev_rondas_con_mascaras.log)

Para $1\le i\le J$, la demanda es $R_i=\sum_m(m-i-1)^+ n_m$.
El [presupuesto firmado](REGIMENES_PARA_CLASES_DOBLES.md) es $e-1+c$.
También se obtiene directamente restando las incidencias repetidas de cada pareja paralela.
El área del tablero es $Kk+\binom k2$.
El cobro ponderado de una secundaria de masa $m$ es
$2(m-2)+\sum_{t=1}^{m-3}t=\binom m2-1$.
La masa dos aporta cero. Luego
$$\sum_{m=3}^{J+2}\left(\binom m2-1\right)n_m=Kk+\binom{k}{2}-e+1-c.$$
El [enumerador](histogramas_por_area.cpp) toma los tamaños en orden decreciente.
Prueba cada cantidad desde cero hasta el cociente del área restante por su costo.
Exige $n_{J+2}\ge1$. En masa tres exige paridad y toma la mitad restante.
Esto enumera exactamente las soluciones no negativas de la identidad.
Se prueban ambas colinealidades.

### Una cota de incidencia para $J=6$

Sean $a=|A\cap D|$ para los tres dobles $D$, y $G=K-2a$.
Sea $I$ la suma de las longitudes de todas las puras.
Se tiene $H+2(e-1)\le I\le H+(e-1)\min(H,J+2)$.
En efecto, sólo $A$ podría superar la segunda masa.
Si $d_x$ cuenta las puras por el unitario $x$, entonces
$\sum_x d_x(d_x-1)\le e(e-1)$ por unicidad de intersecciones.
Cauchy da $I(I-V)\le Ve(e-1)$.

Las secundarias con varios dobles contienen todas $t=3$ dobles si $c=1$.
Su cantidad es entonces $s=1-\mathbf1_{a=3}$.
Si $c=0$, contienen $t=2$ y son $s=3-\binom a2$.
Sean $g_1,\ldots,g_s$ sus cantidades de unitarios, cada una entre cero y $J+2-2t$.
Su contribución al primer nivel es $\sum_h(2t+g_h-2)$.
Las secundarias con un doble aportan $3V-aG-\sum_h t g_h$.
Esta cuenta usa las parejas doble-unitario.
Las puras secundarias aportan $I-G\mathbf1_{a=0}-2(e-\mathbf1_{a=0})$.
Sumando,
$$R_1=3V-aG-G\mathbf1_{a=0}-2(e-\mathbf1_{a=0})+I+
       \sum_{h=1}^s(t-1)(2-g_h).$$
La [enumeración acotada](area_con_incidencias.cpp) usa los extremos de esos intervalos.
Toma la envolvente sobre todos los $a,H$ admitidos.
También podemos omitir $k-3+a\le4$, ya cubierto por cuatro exteriores.
Si falta distribuir área $P$ en masas hasta $m$, la contribución restante satisface
$\lceil2P/(m+1)\rceil\le\Delta R_1\le\lfloor P/2\rfloor$.
Esto proviene de $\binom j2-1=(j-2)(j+1)/2$ para $3\le j\le m$.
El recorte sólo omite intervalos disjuntos.

## Cadenas y anticipos

Una cadena contiene etiquetas $z_1,\ldots,z_l$ entre uno y $k$.
Deben decrecer estrictamente, salvo repeticiones de $k$.
Por cada cadena reservamos dos filas para $z_1$ y una para cada etiqueta posterior.
Cada fila tiene capacidad suficiente y se usa una sola vez.
Las etiquetas en nivel $i$ deben sumar $R_i$.
Estas condiciones implican la construcción pura por el [lema de realización](UNA_CLASE_DOBLE.md).

Primero ensayamos la [variante comprimida](../../continuacion-2026-11-27/informe.md) con recorte de niveles pagados.
Si falla, el [buscador de anticipos](cadenas_anticipadas.cpp) propone una o dos cadenas antes del cobro voraz.
Para cada propuesta descuenta las etiquetas y toma las menores filas suficientes.
La terminación produce las cadenas restantes.
La corrección no depende de agotar todas las propuestas posibles.
Cada éxito del buscador se verifica desde el principio con las sumas $R_i$.
Para cada $u$, debe haber hasta $W-u$ solicitudes de capacidad al menos $u$.
Estas desigualdades bastan ordenando capacidades y solicitudes de mayor a menor.
El cobro voraz comprueba las etiquetas y capacidades durante cada retiro.
Cada éxito paga exactamente las demandas mediante sus restas sucesivas.

## Certificados directos para los perfiles restantes

Para $0\le d\le W-3$, el coeficiente buscado vale
$$h_d=B(d)-B(d-W+K)-\sum_{m=3}^{J+2} n_m B(d-W+m),$$
donde $B(t)=\binom{t+2}{2}$ para $t\ge0$ y cero en otro caso.
En el [numerador por rectas](../../continuacion-2026-11-27/informe.md) sólo restan las rectas a esos grados.
Los puntos pesan uno o dos y sus exponentes son $W-1$ o $W-2$.
Dividir por $(1-y)^3$ da la fórmula. El polinomio termina en $W-3$.
Por tanto el histograma fija todo el vector, incluso si hay varias incidencias realizándolo.

Para cada perfil pendiente entregamos ternas de exponentes de suma $W-3$.
Tomamos todos sus divisores. Esto define un ideal puro.
Se cuentan por grado y se comparan exactamente con la fórmula anterior.
La [búsqueda de ternas](ideales_por_histograma.cpp) usa intercambios aleatorios con semilla fija.
El [verificador](verificar_histogramas_cortos.py) trabaja con enteros y las ternas publicadas.
La validez depende sólo de esas comprobaciones exactas.

| $J$ | Histogramas enumerados | Falla del primer cobro | Tras casos estructurales | Tras un anticipo | Tras dos | Ideales directos |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1.212.395 | 26.196 | 4.390 | 11 | 1 | 1 |
| 5 | 54.686.072 | 78.883 | 78.843 | 103 | 66 | 66 |
| 6 | 242.683.646 | 19.697 | 19.697 | 29 | 29 | 29 |

Para $J=6$ los casos estructurales se retiran antes de enumerar.
Para $J=4,5$ se retiran después del primer cobro.
La unión de todos los casos demuestra el teorema.
Una dilatación común reemplaza cada casilla por un cubo de lado entero. $\square$

La [enumeración independiente para $J=4$](../geometry/REVISION_TRES_DOBLES_J_CUATRO.md) clasifica las rectas por sus dobles.
Para $J=5$, otro buscador entregó 63 certificados independientes.
Los otros tres perfiles exigen menos de tres rectas con dos dobles no colineales.
Eso contradice sus tres secantes distintas. También entregamos ideales numéricos para esos perfiles.
[Segundo verificador de divisores](../geometry/ver_apices_tres_dobles.py) · [Registro](../geometry/ver_apices_tres_dobles.log)

**Alcance.** El argumento combina lemas demostrados y enumeraciones finitas reproducibles.
Quedan abiertas geometrías ponderadas fuera de los rangos cubiertos.

### Reproducción

Desde esta carpeta, ejecutar `python3 reproducir_histogramas_cortos.py --tablas`.
El barrido usa Python 3 y un compilador de C++17.
La comprobación rápida `python3 verificar_histogramas_cortos.py` usa solamente la biblioteca estándar.
[Registro completo](reproducir_histogramas_cortos.log) · [Verificación de los 96 ideales](verificar_histogramas_cortos.log)
El [control del primer momento](../geometry/rev_momento_grado_uno.py) incluyó 112 espacios efectivos.
Verificó 2.577 elecciones ponderadas, incluyendo 420 con $J=6$.
[Registro geométrico](../geometry/rev_momento_grado_uno.log) · [Segunda cuenta de los 29 ideales](../geometry/rev_apices_raiz_6.log)
