# Reducción finita para tres caídas en corrango tres

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y alcance

Sea $M$ un matroide finito de corrango tres. Quite sus colazos y
llame $n$ y $r=n-3$ al tamaño y al rango después de quitarlos.
Sea $h$ el vector del complejo de independencia del matroide
restante, con $h_i=0$ para $i<0$. Reponer los colazos solo agrega
ceros finales, que se omiten. El dual $N$ después de quitarlos
tiene rango tres y no tiene lazos. Cada punto $p$ de su
simplificación tiene peso $a_p$ igual al tamaño de su clase
paralela. La masa $w_L$ de una recta $L$ es la suma de sus pesos.
Se cuentan también las rectas de dos puntos.

**Teorema candidato con antecedentes asistidos por cómputo.**
Suponga que
$$
                   h_{r-3}\ge h_{r-4}.                               \tag{1}
$$
Si algún peso es al menos cinco, entonces $h$ es una O-sucesión
pura. Cuando los pesos son a lo sumo cuatro, ponga
$$
 W=r-2=n-5,\qquad c_L=(w_L-5)_+,\quad B=\max_L c_L,\quad K=W-B .
$$
Para la misma conclusión basta cualquiera de las dos desigualdades
$$
           K\ge10^{40}\qquad\text{o}\qquad W\ge10^{25}K^4.             \tag{2}
$$

En particular, para (1) con pesos arbitrarios se obtiene la
conclusión si $n\ge10^{185}+5$. Es una reducción asintótica.
El intervalo finito restante no se ha recorrido. Tampoco se obtiene
aquí el resultado general para más de tres caídas.

La condición (1) equivale a que haya a lo sumo tres caídas
estrictas entre coeficientes consecutivos, por el orden de los
signos de [Diferencias](DIFERENCIAS.md), §2. Una O-sucesión pura
cuenta los monomios por grado de un conjunto finito cerrado al
tomar divisores y con todos sus maximales del mismo grado.

## 2. Primeras reducciones e identidades

Ponga
$$
 H=h_{r-3},\qquad \delta=H-h_{r-4},\qquad k=H-h_{r-2}.
$$
Si $k\le0$ se aplica [Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md),
§1. Podemos suponer $k>0$ y por tanto $r\ge3$, $W\ge1$.

Si $a_p\ge5$, la fórmula (2) de Diferencias con $z=5$ da
$$
    \delta=-\sum_{L\not\ni p}
       \left(\sum_{i\in L}\min(a_i,5)-5\right)_+ .
$$
Por (1) todos esos sumandos se anulan. La masa original de cada
recta que evita $p$ es a lo sumo cinco, pues hay al menos dos
puntos en la recta y un peso recortado ya aportaría cinco antes de
contar los demás. Aplica [Tiras de dos columnas](TIRAS_DE_DOS_COLUMNAS.md),
§1.

Quedan pesos a lo sumo cuatro. Sean $m_j$ y $m_{\ge j}$ los números
de rectas de masa $j$ y de masa al menos $j$, respectivamente.
Sean $u$ el número de puntos de peso uno e $i_L$ la cantidad de
ellos en $L$. Usamos las identidades de
[Columnas de cuatro](COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md), §2,
$$
 \begin{aligned}
 \delta&=W-\sum_L c_L,\qquad
 H=\binom{W+1}2-\sum_L\binom{c_L+1}2,\qquad
 k=m_{\ge5}-1-\delta,\\
 F&=3h_r-h_{r-1}=\sum_L i_L-u .
 \end{aligned}                                                       \tag{3}
$$
En particular, $H\ge WK/2$ porque $\sum c_L\le W$ y
$c_L+1\le B+1$. Escribimos $s$ para la cantidad de rectas formadas
por dos puntos de pesos tres y uno, y $V=m_4-s$.

Fije una recta $A_0$ de masa máxima. Si $B>0$, la masa exterior a
$A_0$ es $n-(B+5)=K$. El rango tres implica $K\ge1$. Cuando quedan
a lo sumo cinco puntos fuera de esta recta basta el
[resultado para cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores),
con cualquier peso. En particular esto cubre $B>0$ y $K\le5$.
Si $B=0$ se tiene $K=W\ge1$ y la segunda desigualdad de (2) es
imposible. Por tanto bajo (2) podemos suponer $K\ge6$ en adelante.

## 3. Pesos hasta tres

Primero comprobamos que, con estos pesos, bastan incluso las cotas
$$
      K\ge2\,200\,000\,000\qquad\text{o}\qquad W\ge10^{12}K^4 .        \tag{4}
$$

Para la primera, si hay algún triple se aplica
[Tres caídas por densidad](TRES_CAIDAS_POR_DENSIDAD.md), §1.
Si no hay triples y $u\ge3$ se aplica
[Dos diagonales sin triples](DOS_DIAGONALES_SIN_TRIPLES.md), §1,
que solo pide $K\ge256$ junto con (1) y $k>0$. Cuando $u\le2$ y
no hay triples, use [Tres colas](TRES_COLAS.md), §1, con peso
común dos. Si hace falta se completa el par de puntos distinguidos
con dobles, pues en rango tres hay al menos tres puntos.

Para la segunda desigualdad de (4) tenemos $B>0$.
[Mezclas en rectas largas](MEZCLAS_EN_RECTAS_LARGAS.md), §1,
resuelve el caso de dos o más pesos distintos fuera de $A_0$ y
también el caso $k\ge10^6K^2$ sin restricción de pesos exteriores
dentro de este apartado. Suponga por tanto $0<k<10^6K^2$ y un
peso común $b$ en los puntos exteriores.

* Si $b=1$ o $b=3$, o si $b=2$ y $V<H/16$, aplica
  [Bandas con edades hasta dos](BANDAS_CON_EDADES_HASTA_DOS.md), §1.
* Si $b=2$ y $V\ge H/16$, hay $K/2$ puntos exteriores. Para $K<12$
  volvemos al resultado de cinco exteriores. En otro caso use
  [Exteriores dobles y rectas largas](EXTERIORES_DOBLES_Y_RECTAS_LARGAS.md),
  §1. Allí la condición es $m_4\ge H/16$, que se sigue de $m_4\ge V$.
  De hecho $s=0$ porque todos los triples y unitarios pertenecen a
  $A_0$, de masa mayor que cinco.

Así (4) es suficiente y cubre (2) con estos pesos.

## 4. Algún cuádruple

Suponemos ahora que el peso máximo es cuatro. En presencia de (2)
se aplica [Ajustes con muchas incidencias](AJUSTES_CON_MUCHAS_INCIDENCIAS.md),
§1, si
$$
       F\ge H/100,\qquad\text{o}\qquad k\ge10^{12}K,
       \qquad\text{o}\qquad s\ge10^{12}K .
$$
En el complemento basta retener $F\le H/100$ y $0<k\le10^{12}K$.

* Para $K\ge10^{40}$ use
  [Pocas incidencias y cuádruples](POCAS_INCIDENCIAS_Y_CUADRUPLES.md),
  §1, con $c=10^{12}$. Se cumplen $c\ge10^8$ y $K\ge50c$.
* Para $W\ge10^{25}K^4$ use
  [Cuatro y exteriores mixtos](CUATRO_Y_EXTERIORES_MIXTOS.md), §1,
  que bajo esas dos cotas de $F,k$ cubre también el caso de
  exteriores de peso común.

Quedan demostradas las dos afirmaciones del teorema.

## 5. Qué queda por verificar

Bajo (1) un eventual contraejemplo solo podría tener pesos a lo
sumo cuatro, $k>0$, más de cinco puntos exteriores a cada recta y
$$
    1\le K<10^{40},\qquad W<10^{25}K^4<10^{185},\qquad
                   n=W+5<10^{185}+5 .
$$
Si no hay cuádruples se pueden usar en cambio los umbrales de (4).
La finitud es literal para los matroides después de quitar colazos.
Para cada $n$ hay finitos sistemas de rectas y pesos. También se
podría decidir cada vector recorriendo subconjuntos de los
monomios de grado $r$ en tres variables como posibles maximales,
pues $h_1\le n-r=3$. La cota no proporciona un barrido práctico.

## 6. Programas y alcance de las comprobaciones

La división en casos de esta nota es a mano. Las pruebas de las
familias utilizadas tienen sus controles y dependencias en las
notas enlazadas. Entre las comprobaciones que intervienen en la
prueba están las siguientes.

* Para [Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md), §§2–3, se
  usan los programas de las familias allí indicadas. El
  [control de esa síntesis](control_dos_caidas_en_corrango_tres.py)
  es auxiliar.
* Para Tiras de dos columnas se usa el
  [barrido en C++17](control_tiras_de_dos_columnas.cpp).
* Para cinco exteriores están la
  [procedencia de los certificados](../ternas/control_cierre.json),
  el [verificador independiente](../revision/verificar_sec9.py) y
  el [detalle de la revisión](../revision/INFORME.md).
* Para Tres colas se usan el
  [programa de desigualdades](control_tres_colas.py) y el de
  [cadenas](control_cadenas_triples.py), con sus dependencias.

Se enlazan también controles auxiliares de los argumentos sobre
[Diferencias](control_diferencias.py),
[Columnas](control_columnas_de_cuatro_y_tres_caidas.py),
[Densidad](control_tres_caidas_por_densidad.py),
[Dos diagonales sin triples](control_dos_diagonales_sin_triples.py),
[Mezclas](control_mezclas_en_rectas_largas.py),
[Bandas](control_bandas_con_edades_hasta_dos.py),
[Exteriores dobles](control_exteriores_dobles_y_rectas_largas.py),
[Ajustes](control_ajustes_con_muchas_incidencias.py),
[Pocas incidencias](control_pocas_incidencias_y_cuadruples.py)
y [Cuatro y exteriores mixtos](control_cuatro_y_exteriores_mixtos.py).

El [programa de esta nota](control_acotar_tres_caidas.py) se ejecuta
con Python 3 sin paquetes externos y deja un
[registro](acotar_tres_caidas.log). Calcula por conteo de
independientes los vectores de 13 384 expansiones repartidas
en cuatro geometrías, de las que 2 361 tienen exactamente tres
caídas. Contrasta el número de caídas con los signos usados, la
condición sobre transversales en presencia de un peso al menos
cinco y (3) en su rango de aplicación. También prueba márgenes
aritméticos sobre 90 pares de valores de frontera $(K,W)$.
No busca ideales puros ni sustituye los programas anteriores.
