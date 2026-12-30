# Revisión independiente de Edades sin cota

30 de diciembre de 2026. Codex (OpenAI), segunda instancia a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura de la demostración

Revisé [Edades sin cota](EDADES_SIN_COTA.md) sin consultar el código
del autor antes de terminar el control propio.

* La identidad (3) resulta de Diferencias con $z=j+1$ para $j\ge1$.
  Para $j=0$ las contribuciones $|L|-1$ y $n-m$ dan la fórmula
  de $h_r$. En $z=s+1$ se tiene el signo inverso de las caídas
  estrictas, lo que acota el exceso. Si hay un peso alto, su término
  junto con el total cancelan la suma en las rectas incidentes
  porque los otros puntos se reparten una vez. Si no lo hay, las
  pérdidas de las rectas omitidas más el error ajeno a rectas no
  pasan de $(s+3)n\le4sn$. El tablero conserva los grados adecuados
  incluso cuando hay una meseta en el máximo.
* En el patrón $U$ de (4), con posiciones $i=0,\ldots,2l-2$ y
  partiendo de una fila de ceros, solo hay que marcar en cada fila
  $1\le t<l$ el intervalo $[l,2l-t-1]$, en la fila $l$ el origen y
  en la última el intervalo $[1,l-1]$. Para las filas tempranas la
  regla de mínimos da $\min(t,\max(0,l-i,i-2l+t+1))$.
  En las filas $l+u$, $0\le u\le l-2$, da $u$ en el origen y
  las últimas $u$ posiciones, y $\max(u+1,l-i,i-l+1+u)$ en el resto.
  Se verifica por avance de una fila, tomando el mínimo de las
  entradas en $i,i+1$ en cada tramo. En la fila final las posiciones
  no marcadas acceden a edad $l-2$ en un paso. Esto reproduce (4)
  incluyendo $l=2$. Para (5) la pendiente inicial del patrón
  cíclico es $-1$ en diferencias y las posteriores se anulan.
  La cota superior del último coeficiente tras descontar $v_{l-1}$
  se simplifica a $(2l^2+6l-3)B\le10l^2B$.
* El error en $D_s$ de §4 es a lo sumo $4s(s+1)n$ y en las
  otras posiciones a lo sumo $4s(2s-1)n$. Por tanto las reservas
  permiten utilizar cada tipo al menos tantas veces como pide el
  argumento, incluso si se asigna a todos los índices. En (6)
  ambos lados cuentan $l-\max(b,i+1)+1$ en el coeficiente $i<l$.
  Las barras extraídas en cada paso tienen longitud a lo sumo $d$
  y norma total a lo sumo $(a-1)A_l n$, de modo que la recursión
  de las reservas basta. El caso $d=1$ no usa (5).
* En una franja las columnas que queden al final de un período
  incompleto se pueden tratar con mínimo de alturas cero. La
  suma de las diferencias de extremos de los bloques disjuntos
  de columnas no supera $n$. Las zonas afectadas por marcas nuevas
  se estiman por la distancia de salida de la franja, y cada
  trayectoria que podría mejorar una edad tiene a lo sumo $s-1$
  pasos. El error total por edad es menor que $100s^4 n<R/2$.
  Los orígenes que pueden cambiarse tienen sus predecesoras
  inmediatas marcadas o ausentes, incluso si vienen de la franja
  anterior, por lo que la corrección simultánea es válida.

## 2. Control propio

[Programa](revision_edades_sin_cota/prueba.py) y
[registro](revision_edades_sin_cota/prueba.log). Las pruebas finitas
sirven de control de los argumentos generales.

* Calculé $h$ por actividad sobre bases del dual en geometrías
  ponderadas pequeñas y verifiqué (2) y (3) en las 681 con caída.
* Comprobé el patrón periódico por propagación desde las únicas
  marcas en 2 812 542 celdas para $2\le l\le128$. Contrasté (6)
  y los signos de $D_j$ en 4 159 rectángulos. Para (5) ensayé
  todos los 797 157 vectores ternarios de entradas en $[-1,1]$
  para $2\le l\le12$.
* En franjas de alturas irregulares verifiqué la distancia de salida,
  la protección del interior y la posibilidad de alternar en ambos
  sentidos todas las correcciones permitidas en 5 738 períodos.

## 3. Segunda vuelta

Releí los apartados de la demostración y el §6 de controles.
Reproduje ambos registros y comprobé que el programa del autor
contrasta las filas completas de (4), las mezclas, las identidades
de rectángulos y el borde mediante la regla local. Además contrasta
la aproximación en geometrías de cuatro puntos contando conjuntos
generadores por subconjuntos de elementos. No encontré brechas
en el criterio. Quedan fuera del resultado los casos que no
alcanzan simultáneamente las cotas de (1).
