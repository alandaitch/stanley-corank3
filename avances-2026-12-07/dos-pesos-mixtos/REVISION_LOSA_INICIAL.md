# Revisión de Una losa inicial para tres centros independientes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura matemática independiente

Se revisó [Losa inicial](LOSA_INICIAL.md) en dos vueltas.
La primera lectura y el control propio se completaron antes de consultar el programa del autor o su registro.
No quedan objeciones a las pruebas candidatas a mano.

**§§1–2.**
En el plano quedan al menos $q_0-1-a$ rayos privados intactos en cada centro.
La estimación de $B_H$ descuenta la recta mayor además de las rectas que tocan los centros o los puntos quitados.
Es suficiente, pues
$$
  5(q_0^2+q_0-(a+3)(q_0+1))-4(q_0^2+q_0-2-a)
   =(q_0+1)(q_0-5a-15)+8+4a>0 .
$$
La aportación de una parte $z$ al primer momento de $F$, contando desde uno, es $z\tau+\binom\tau2$.
Al quitar la corrección de las partes consecutivas queda el incremento total de área entre $n'$ y $n$.
La corrección del índice uno deja precisamente (6).
En particular se debe usar $E'$ en el conteo de filas.

**§3.**
Las frecuencias del problema reducido pueden usarse sin construir puntos reducidos.
[Dos prefijos](PREFIJOS_DOBLES.md), §2, necesita una diferencia suficiente al comparar un nivel aún activo con el anterior y al examinar el sucesor del último índice especial.
Para un nivel $i\ge2$ aún activo se tiene $R_i>k-i$, lo que da $t_i\ge2i+1$.
Las ofertas de los dos prefijos y los cargos a reservas de Dos prefijos, §4, dependen de los tamaños del tablero, el número de niveles, el presupuesto y ese orden estricto de los restos.
El argumento con $L(l,i)$ reemplaza el uso restante de las desigualdades de incidencia.
La desigualdad estricta $L(l,i)<R_i-k+i$ se refiere a pagos con demanda todavía positiva después de ellos, como requiere la inducción.

En ambas paredes, (4) da los primeros pagos $k$ hasta $s$.
En la pared del segundo prefijo, si $b\ge3$, entonces $A\ge s+2$.
Esto da la cota de tiempos de [Torres](TORRE_POR_CORRIDAS.md), §4.
Para un ajuste en $j$ solo se mira hasta $\ell=b$.
Una etiqueta positiva con $\ell-1=s+1$ da $D_{s+1}>k-(s+1)$, de modo que la última diferencia no puede omitirse en ese caso.
El déficit de la primera cadena es a lo sumo $\ell-1$.
Restándolo de $2(\ell-1)$ queda al menos $j$, lo necesario para redondear hacia arriba en Torres.

**§4.**
Los cortes de los pisos finos se apoyan en la losa gracias al tamaño de sus partes interiores y a las cotas de ambas partes extremas.
La pared del tercer centro recibe la losa completa por (1).
Las $\tau$ nuevas columnas de cada torre restauran exactamente los valores retirados, y su altura es constante $n'-w_p$ o $n'-w_q$.
El enlace entre el tramo constante y el resto no puede producir una esquina deficiente fuera de la proyección.
Para las aristas de tamaños positivos se tiene igualdad de longitudes en $r$ sobre $pr,qr$ y en $q$ sobre $pq$.
Esto permite aplicar [Cubo](../h-salto/CUBO.md) incluyendo paredes con defectos.

**§5.**
Se aclararon dos detalles tras la primera lectura.
Basta $\max P\le H$ junto con $\max S=H$.
Si un lado de $r$ está vacío se elige un extremo no unitario para ese lado, posible por los dos rayos privados de tamaño máximo.
Así, ni el prefijo ni el sufijo de masa uno pueden impedir los cortes de la composición.
Las posiciones interiores prohibidas están a distancia al menos $H$.
Con el conteo de unos se obtiene la cota (7).
En los índices altos hasta $H-1$ se usa $1/5+1/19<11/40$.
Para $i\ge H$ verifiqué la expansión de $R_i+i-L(x+1,i)$ al sustituir $R_i$ por $t_i(K-i-1)$.
El máximo cuadrático es $K^2/2$.
Finalmente $D_s$ recibe las dos contribuciones de $B_{H-1},B_H$, con las pérdidas de los doses y de a lo sumo $n/H$ en $P$.
Esto prueba las condiciones del criterio.

## 2. Comprobación propia

[Programa](revision_losa_inicial/control.py) y [registro](revision_losa_inicial/control.log) con Python 3.12.
Se probaron listas de tamaños del plano proyectivo para 13 órdenes entre siete y 31.
En cada orden se probaron 16 variantes aritméticas, incluyendo la lista original.
Se varían la descomposición de algunos rayos, el tamaño del lado común que puede pasar a cero y los dos residuos de acortamiento que valen uno o dos.
Para las variantes no se exige realización geométrica.

Se admitieron 208 perfiles, 104 de ellos con lado común vacío.
Se comprobaron los cortes de la losa, las fórmulas del área y los aportes, los pagos con disponibilidad efectiva de filas, las etiquetas de las dos cadenas, los histogramas de los pisos y las condiciones de proyección de las torres.
Hubo 208 ajustes en total.
Los numeradores de las dos paredes se calcularon directamente con las alturas de sus columnas y se compararon con las clases de rayos.
Además se verificaron las desigualdades del corolario para 1.957 elecciones de extremos en el intervalo de bajas, contando todos los enteros de 20 a 1.000 como parámetros numéricos.

## 3. Segunda vuelta

Se releyó el texto corregido y se contrastó el §6 con el programa del autor.
Su control construye las composiciones, verifica las ventanas y coteja los numeradores completos en 111 geometrías.
En la comprobación del autor se usó el módulo de Dos prefijos.
Se reprodujeron ambos registros sin diferencias.
Los cálculos no intervienen en las pruebas a mano.
