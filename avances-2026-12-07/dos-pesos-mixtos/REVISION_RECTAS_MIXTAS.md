# Revisión de Rectas mixtas y Rectas BBB

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Giros y caras de Rectas mixtas

Revisé sin consultar código del autor. Las cotas de Árboles con rectas compartidas dan $r-\gamma\le K+r-\tau\le3\gamma$ y excluyen al máximo de la intersección. Al elegir las letras intermedias del enlace antes que las demás de su peso se emiten primero todas las mínimas ajenas al enlace. La retención se puede decidir independientemente en cada cara, pues la fila virtual solo fija masas. En las dos construcciones el primer peso de la palabra es $K$, suficiente para la cota inicial.

Con una terna $BCC$ se puede imponer la primera pareja $S$ de $R_0$ porque la demanda es positiva y se conserva la capacidad máxima de esa fila. La proyección a $R_1$ usa solo la cota de anchura $(c-1)\gamma$ y las dos posiciones disponibles para cada caja de la base. La elección de esa primera pareja no las afecta. La cara en la losa de $R_0$ usa índices entre 0 y $c-3$, salvo que la losa es vacía para $c=2$. El traslado de la base solo aumenta $x$ en $\beta$. Se obtienen los dos testigos indicados con la masa parcial $D_0$ y los traslados posteriores en $y$ conservan $D-y-1$.

Cuando hay $BBC$ y falta $BCC$ se gana la desigualdad $2\beta\le M$. La rotación de Giros para BB usa dos traslados, en $x,z$. En las cajas de $R_0$ el mayor de los dos anchos es $\beta+j\gamma$ y en las de $R_1$ es $\beta+(c-j)\gamma$. Alcanzan respectivamente los cortes de índices $j-1,c-j-1$. Con $c=1$ ambas filas son vacías. El caso $b=2$ no exige $L$ en $P$ por uso previo del único par $BB$. El nuevo término con dos letras intermedias en los extremos admite los cierres de $CC$ en el caso $p=c$, porque nunca se borran posiciones consecutivas. Cuando $p=c-1$ se usa en una fila sin cierres de $CC$.

## Ronda 2. Empalmes de Rectas mixtas

Comprobé la rama $J\ge b-1$ con las dos mixtas en $R_2$ contra Giros para BB, §3, y con una contra §4. La nueva palabra (2) en $s=0,k=1$ conserva todos los cupos. Tras la última potencia $B^{b-2}$ el desplazamiento es $\beta$, que permite retroceder un bloque individual si el corte cae en una pareja.

Con $1\le J\le b-2$ y $b=3$ la terna $BBC$ excluye la terna $BBB$. En la rama de cuatro o más letras intermedias la resta de una mixta deja $J'\le b-3$. La demanda de puras de $B$ sigue cubierta porque $J'\le J$, y la de puras de $C$ en las filas $R_j$ es cero. Tras invertir cuando corresponde, el transporte deja dos letras $B$ juntas al final, o justo antes de la única $C$ reservada por BC completo. Si hay una mixta en $R_3$ es la inicial. Esto justifica las formas de (3). En el enlace con $R_2$, el corte anterior al primer bloque que contiene $B$ se sirve con el desplazamiento $2\gamma-\beta$ o con $\gamma$ en el índice adyacente. El corte tras la segunda $B$ se sirve después de la pareja con ventaja $\beta$. El pago en $R_1$ completa la cantidad $J$.

## Ronda 3. Apéndice Rectas BBB

Si falta toda terna $CCC,BCC,BBC$, la intersección, ajena al máximo, tiene que ser $BBB$. El giro $y,z,x,y$ es el de Giros para BB, §6, al cambiar los nombres de los ejes. El peso $3\beta$ del enlace implica $3\beta-\gamma\le M\le3\gamma$, de donde $\beta\le4\gamma/3$. La cara tras las tres primeras losas utiliza todas las letras mínimas en los cortes siguientes a $K$. Revisé el índice $j=c$ en las dos losas no iniciales y la posibilidad $c=1$. El traslado triple de la base da exactamente $D_0-y-1=2\beta+(i+j+2)\gamma$.

Con $b=4,s=4$, la parte $BCCB$ tiene las cuatro ventajas $\gamma,0,\beta,0$ y la parte final $CCB$ tiene $\beta,\beta-\gamma,\beta$. Con $s<4$ basta la pareja intermedia disponible fuera de la terna ya formada. Con $b\ge5,s<b$ el transporte y la inversión dan los dos grupos de $B$ porque las cuentas se truncan a 2 o 4. Con $s=b$ el caso de cinco letras da $CB,CB,BC,CB,C$ después de abrir $L$. Para seis letras hay dos parejas y una individual al final. Desde siete letras, al bajar hasta seis se conservan tres parejas. Al abrir y borrar en la primera y luego en la última queda exactamente la pareja central en $R_4$. La ventana que usa $j-2$ letras después de la segunda $B$ se aplica solo cuando $j\ge u+l+2$, por lo que el testigo ya incluye la última $B$ de $R_4$ y su avance $2\beta-2\gamma$ no supera $\beta$. La oferta total de puras, contando el pago obligatorio de $R_2$, da dos plazas con $b=5$, cuatro con $b=6$ y al menos $\binom b2/3$ desde siete.

## Ronda 4. Control independiente

El [control](rev_rectas_mixtas.py) usa el [verificador de cajas de la revisión anterior](rev_bb_giros.py). Sobrestima la base por las cajas de la cota por grado, calcula las proyecciones directamente y comprueba los dos ejes para los valores enteros del intervalo local de $M$. Incluye las palabras nuevas de los enlaces en ambas notas y agrupaciones de puras. Para $2\le\gamma\le5$, $\gamma<\beta\le2\gamma$ y las subcotas correspondientes a cada giro se obtuvieron 813 controles de caras y 5019 ventanas. El caso general de descenso desde seis o más letras con $s=b$ se verificó a mano.

Dictamen favorable a las dos notas, dentro de las hipótesis indicadas.
