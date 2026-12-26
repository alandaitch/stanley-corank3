# Revisión independiente de Máscaras por nivel

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura matemática

Se revisó [Máscaras por nivel](MASCARAS_POR_NIVEL.md) en dos vueltas.
La primera precedió a la lectura del programa y del registro del autor.
Se escribió y ejecutó un control independiente antes de leerlos.
No se hallaron objeciones de fondo.
Se pidió explicitar que $K$ es entero y así quedó en el texto.

**§2.**
La capacidad hacia cada destino cuenta solamente las letras permitidas en ese nivel.
El corte mínimo con destinos fijados del lado del sumidero da exactamente (1).
Las aristas auxiliares preservan el balance total de cada grupo.
Por diferencias, si $F_j$ alcanza un mínimo negativo, $b'_j\ge b_j$ y $b'_{j+1}\le b_{j+1}$.
Dentro de cada fila las letras tomadas del nivel forman un prefijo del grupo.
Por ello las primeras $m_{j+1}$ reciben al menos la proporción indicada del total.
Las letras omitidas en el piso superior no pueden interrumpir los pares de precios.
En efecto, en el piso inferior sus diferencias de coste son mayores que uno.
El resto de la cuenta usa las diferencias orientadas pares de [Suavizado](SUAVIZADO_POR_COLORES.md), §3.
La cadena de desigualdades fuerza igualdad incluso con la proporción fraccionaria.
Así se propaga el mínimo hacia los extremos, absurdo.
El ajuste binario se hace entre copias efectivamente existentes, por lo cual conserva las máscaras.

**§3.**
El costo de cada incremento de la columna apartada es hasta $H+1\le K$ en (4).
La condición sobre $f_1$ incluye los ceros en la primera comparación de frecuencias.
Si $H=0$, toda la columna tiene soporte de tamaño menor que $KL$.
También en ese caso el argumento de la cola da (5).

Para revisar (6), en el primer índice con $d_i>t$ se tiene $d_i=t+1$.
Como $i\ge t+1$ se cumple $(i-1)(t+1)\ge it$.
Las filas anteriores aportan al menos $it/2$ por (5).
Cada fila inactiva posterior aporta al menos $t/2$.
Poniendo $a=W(t)-W(t+1)$, las activas aportan $W(t)+at$.
De ahí $nD\ge 2W(t)+nt+at$, la recurrencia anunciada.
La cota de (6) satisface la recurrencia con igualdad y domina el valor inicial.

**§§4 y 5.**
Para (8) basta absorber el redondeo y el término $4KQ/(1-Q)$.
En efecto, este último es menor que uno y $2/m_{j+1}<1/(4K)$ cuando corresponde.
Con (8) la diferencia $b_j-b_{j+1}$ basta para mantener anchos no crecientes.
El margen $4K$ cubre las repeticiones adicionales del hueco y los demás niveles.
La cota (9) usa la corrección solo para el grupo marcado.

Una lista de altura $h$ contribuye $h+1$ a cada $I_j$ con $j\le h$.
Su demanda relativa por los primeros $s$ niveles es
$s(2h+1-s)/(h(h+1))=G_h(s/h)$.
Así la misma ponderación da la cota por concavidad y la identidad de $Dx$.
Si $x>v$ entonces $D(1-v)\ge1$ y $D(x-v)\le1/128$.
De ahí $1-v\le2(1-x)$, incluso muy cerca del extremo.
La comparación final usa $6K/n+1/(D+1)\le1/K$, pues $D+1\ge n-4K$.
Al invertir las filas se aplica [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md), §2.
La última columna restituye el estado completo.
Las columnas marcadas nulas disponibles completan los $m$ centros.

## 2. Una simplificación de los cortes

**Lema candidato a mano.**
En (1) basta comprobar los prefijos ordenados por cociente $b_{g,j}/m_{g,j}$ no creciente.
Se admiten desempates arbitrarios.
No se necesita (2) para esta equivalencia.
Con (2) se puede respetar el orden de niveles de cada grupo.

En efecto, sume anchos en abscisas y demandas en ordenadas.
Una los puntos de los prefijos por segmentos, comenzando en $(0,0)$.
Cualquier subconjunto de índices queda debajo de esa poligonal o sobre ella.
Para verlo, tome $t$ igual a su ancho total.
Use hasta $t$ el prefijo de ancho exacto permitiendo una última fracción.
El ancho que falta al subconjunto dentro del prefijo iguala al sobrante fuera.
El primero tiene cocientes mayores o iguales que el segundo.
La poligonal en $t$ domina por tanto la demanda del subconjunto.

Por otra parte $C(t)=\sum_r\min(d_r,t)$ es cóncava.
Con las desigualdades en los prefijos domina también todos los segmentos.
Resultan las desigualdades para cada subconjunto, siendo inmediata la recíproca.
La afirmación sobre orden de niveles se sigue dividiendo (2) por $m_{g,j+1}$. $\square$

## 3. Control independiente

Véanse el [programa](revision_mascaras_por_nivel/control.py) y el [registro](revision_mascaras_por_nivel/control.log).
Son datos de control y no intervienen en la prueba.

- Para seis filas se recorrieron todos los pares de estados inicial y final comparables.
  Se usaron siete familias de máscaras indicadas como alturas por letra en el registro.
  Se probaron todos los órdenes y demandas permitidos por (1), (2) y el balance.
  La búsqueda directa conserva cada estado y los totales por nivel alcanzables.
  Se realizaron las 971 instancias, contando órdenes y estados extremos.
  En 103 se usó un nivel de ancho estrictamente menor que el anterior.
- Se ensayaron 90 perfiles de espacios afines sobre cuerpos de órdenes
  $2,3,4,5,7,8,9,11,13$.
  Se tomó la menor dimensión con $n\ge128q^2$.
  Por dirección se conserva una subrecta de tamaño fijo en cada recta.
  Las parejas descartadas se hacen ordinarias.
  Cada dirección marcada recibe un centro compartido por sus subrectas disjuntas.
  Se completan las parejas restantes con rectas ordinarias, agregando centros hasta dos si faltan.
  Esto define las geometrías sin necesidad de construir las coordenadas.
  Se observaron 271 descensos estrictos de ancho.
- Para $3\le K\le20$ se ensayaron 72 perfiles numéricos sin exigir geometría.
  Se usó $n=128K^2+K-1$, con $n$ rectas marcadas de tamaño $K$ y $m=K$.
  Todos exigieron la corrección de (9), hasta un déficit $I_j-nm_j$ de 19.
- En ambos ensayos se obtiene el retiro marcado por búsqueda binaria del máximo residual.
  Se comprueban (5) al final de cada tramo constante y (6) en cada umbral entero.
  Dentro de un tramo constante el último prefijo es el más exigente en (5).
  Se verifican los anchos, (2) y los cortes por el §2 de esta revisión.
  No se generan las tablas grandes.

## 4. Segunda vuelta

Se revisaron los seis apartados definitivos, el programa del autor y su registro.
Los dos programas reprodujeron sus respectivos registros.
No quedaron observaciones pendientes.
