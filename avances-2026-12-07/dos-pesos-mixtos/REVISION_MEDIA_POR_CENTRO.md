# Revisión de Dos sectores y la masa media por centro

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Audité [Media por centro](MEDIA_POR_CENTRO.md) sin consultar programas ni registros del autor. El examen a mano se complementa con un control propio de las ventanas abstractas.

## Primera ronda. Hipótesis, rayos y proyección

Cada recta por el centro de la fila aporta a lo sumo un centro anterior. Así cada bloque lleva cero o una letra de centro. Un grupo de $Q$ en la recta con el centro siguiente todavía está íntegro y libre, porque un centro anterior en esa recta daría tres centros colineales. Es el mismo grupo al cambiar la fila. Por eso $r_{m-1}$ se añade exactamente al peso $W$ del centro que ingresa. Las dos reservas $r_{m-1}$ y $r_m$ de una misma fila se refieren a bloques distintos siempre que existan las dos. Un centro posterior en otra recta no impide tratar su grupo actual como un bloque ordinario.

El peso del último centro nunca participa en una fila posterior ni en una ventana. Después de dividir por $K>0$, las letras de centros están entre $b$ y $b+\sigma$ y la mayor disponible en un paso es $W$. Los ordinarios pesan a lo sumo uno y los mixtos a lo sumo $W+1$. La zona abierta de una mixta está contenida en el intervalo abierto de longitud uno a partir de su inicio. Alternar la lectura no cambia la condición física sobre las dos palabras de cada paso, porque por complementos el avance $v$ pasa a $W-v$.

Revisé la [entrada uniforme](REDUCCION_PESOS.md) en las coordenadas de proyección de las cajas. Con cortes abiertos $s_i<s_j$ una caja proyectada necesita un corte de bloques en $[s_i,s_j]$. La lista se puede ordenar primero por grupos y abrir después. Si cada grupo inicial tiene una o dos letras, no desaparecen dos cortes consecutivos, así que queda el corte necesario, incluso para $j=i+1$. Por eso se puede elegir el extremo que contiene el grupo $r_0$. Para rango menor que tres se usa el vacío. En el caso general la hipótesis de entrada incluye el extremo que se necesitará, salvo que no exista ese grupo. Con un solo centro basta esa entrada. Si todas las rectas mixtas de al menos tres puntos son ternas, cada grupo de base tiene a lo sumo dos miembros, de donde $K\le2u$ y el umbral particular de §1.

## Segunda ronda. Relleno y ventanas iniciales

Verifiqué $b\ge 7d$, $p=d/2-3$ y $k(\mu_m-\mu_{m-1})=k(W-\mu_{m-1})/m\in[0,\sigma]$ para $0\le k\le m$. Para $m\le m_0$ se cuenta con $D\ge md+p$. El objetivo de inicio siguiente menos el de inicio anterior y el bloque intermedio es al menos $d-\sigma-1>0$. La necesidad acumulada de ordinarios es creciente dentro de cada sector.

Con dos sectores no vacíos, sumando los últimos objetivos y sus dos bloques, la necesidad total se acota por $m\mu_m+md+2\sigma+2$. Queda al menos una unidad de margen, pues $p=2\sigma+3$. Al descontar todos los bloques con centro se obtiene la misma comparación entre ordinarios requeridos y disponibles. El grupo reservado se puede retirar de antemano y aportar al primer relleno alto, ya que mide a lo sumo uno y el objetivo inicial alto es $2d$. En cada sector rellenar sin pasarse nunca agota de más la capacidad del otro sector. Si un bloque no cabe se pierde menos de su masa, a lo sumo uno, y ese bloque sigue disponible para más adelante. El error permitido de dos alcanza. Para $m=1$ solo hay un centro entrante en el lado bajo y la reserva sigue en el extremo opuesto.

Los tamaños de los dos sectores dan exactamente estos enfrentamientos físicos al intercambiar los lados. El alto nuevo usa tantos bloques como el bajo antiguo, y el bajo nuevo uno más que el alto antiguo. Al pasar de bajo a alto con el mismo índice $j$, el inicio avanza entre $2d-2$ y $2d+\sigma+2$. Al pasar de alto a bajo para $j\ge1$ el avance desde el inicio de índice $j-1$ es
$$
 \mu_m-d+(j-1)(\mu_m-\mu_{m-1})+\eta,\qquad |\eta|\le2 .
$$
Resulta al menos $b-d-2$ y a lo sumo $b+2\sigma-d+2$. En ambos pasos hay avance no negativo y queda al menos uno hasta la masa $b$ de referencia, por $d=4\sigma+12$. La zona de toda mixta interior queda dentro de un bloque antiguo, incluidos los extremos junto al relleno sobrante.

En la primera posición baja sí importa la identidad del grupo de base. La masa del bloque es $W+r_{m-1}$ y la zona llega exactamente a $r_{m-1}$. Cuando la reserva existe es el primer bloque de la lectura antigua por ese lado. Si no existe, la zona es vacía. Esto incluye el paso desde la fila cero cuando $m_0\ge1$.

## Tercera ronda. Promedios y reserva final

Al invertir (3), un corte antiguo de $k$ centros en el sentido nuevo corresponde a un corte de $m-1-k$ en el antiguo. La igualdad $S_{m-1}=r_{m-1}+(m-1)x_{m-1}$ transforma los límites en $kx_{m-1}-4d$ y $kx_{m-1}$. La excepción antigua del origen se vuelve el corte total, nunca prohibido. Para un inicio $s$ de (4) los cortes antiguos con un centro más o posteriores miden por lo menos
$$
 (k+1)x_{m-1}-4d\ge kx_{m-1}+3d\ge s+1 .
$$
Con $k$ o menos miden a lo sumo $kx_{m-1}\le s$, siempre dejando aparte el total. Esto vale aunque el inicio sea el del último bloque reservado.

Si $m_0=0$, en la fila uno los ordinarios van primero, incluido $r_1$ al inicio si existe. El único centro va al final en el extremo de la antigua reserva $r_0$. La ventana se verifica desde ese extremo como en la segunda ronda. Los cortes positivos de cero centros miden entre $r_1$ y $D<d+p<4d$, y el total es $r_1+x_1$.

Para $m\ge2$ la elección $\lambda=x_m$ centra todos los bloques tras el eventual $r_m$ inicial. Si gana el segundo término del máximo, al retirar también el bloque final quedan exactamente $m-1$ centros con masa total de bloques $(m-1)x_{m-1}-r_m$. Por tanto la suma centrada es cero en ambos casos. Las masas centradas están en $[-A,C]$ porque los bloques de centro antes de centrar miden entre $b$ y $b+\sigma+1$, mientras los ordinarios no cambian. La regla de signos mantiene la suma entre cero y $A+C$. Si falta un signo, la lista restante de un solo signo llega monótonamente a cero. El caso $A=0$ obliga a todos los términos a ser cero.

Volví a calcular las cotas para los índices extremos, en especial $m=2$. De $D<md+p$ se obtiene $D/(m-1)<2d+p$ y $D/m<3d/2$. En particular
$$
 A+C\le2\sigma+1+D/(m-1)<3d-4.
$$
Con $\lambda=x_m$ se tiene incluso $A+C<2d$, y de la segunda opción del máximo se sigue $r_m+k\lambda\ge kx_{m-1}$ para $k\le m-1$. La cota superior de (4) usa $m(x_m-x_{m-1})\le\sigma+1$. La de (3) queda inmediata. La igualdad entre las dos opciones no obliga a reservar.

Si hay reserva, $r_m+k(\lambda-x_{m-1})=r_m(1-k/(m-1))\in[0,1]$, suficiente para (4). Además
$$
 (m-1)(\lambda-x_m)=x_m-W-r_{m-1}\le \sigma+D/m .
$$
Para $k\le m-2$ los términos con $D$ del exceso superior de (3) suman exactamente $2D/m$ al sustituir $k$ por $m-2$. La cota resultante $3\sigma+1+2D/m$ es menor que $4d$. Para $k=m-1$ el último corte antes del reservado tiene suma centrada cero. Los otros cortes de ese recuento no lo exceden, por positividad de las masas originales. El total tiene exceso cero. Por abajo basta $\lambda\ge x_m$ para los cortes previos al final. Esto verifica (3) completo, con la excepción declarada del origen.

## Cuarta ronda. Hueco entre sectores y cambio de lectura

Si $m=m_0\ge1$, $D=md+\tau$ con $p\le\tau<d+p$ y $\tau-r_m>0$. Desde el extremo alto, con $k<H$ centros el siguiente inicio alto da la cota superior de (3), pues $x_m\ge\mu_m+d$. Para $1\le k\le H$, el centro alto precedente da margen inferior $d-\sigma-2$ sobre $k(\mu_m+d)$. Basta porque
$$
 r_m+(k/m)(\tau-r_m)\le1+(d+p)/2\le d-\sigma-2 .
$$
Para $k=0$ el primer corte positivo alcanza $r_m$ por la reserva.

En el sentido opuesto, con $l=m-k<L$ centros el siguiente inicio bajo está a lo sumo en $l(\mu_m+d)\le lx_m$. Tomar complementos da el límite inferior de (3). Con $1\le l\le L$ el último centro bajo leído da al menos $lx_m-(d+\sigma+2+\tau)$, y $d+\sigma+2+\tau<4d$. Por complementos resulta el límite superior. Con $l=0$ se usa el total.

En todos los cortes del hueco central se tiene exactamente $k=H$, $l=L$. La cota inferior viene del bloque alto precedente y la superior del bajo precedente desde el otro extremo. Para $m_0=1$ no hay bloque alto precedente y la misma cota inferior se obtiene de $r_m$ para todo corte positivo con $k=0$. No hacen falta límites sobre la cantidad de cortes ordinarios en el hueco. La fila siguiente se lee desde el lado bajo anterior, como exige la inversión de (3). Si la construcción termina antes no se necesita este enlace.

## Quinta ronda. Control propio

Ejecuté el [control independiente](rev_media_por_centro.py) sobre palabras abstractas. El [registro](rev_media_por_centro.log) contiene 576 sucesiones de diez pasos, con 508 357 cortes antiguos positivos. Para cada uno se buscó el primer corte nuevo que lo alcanzara y se verificó directamente su avance. Hubo 480 enlaces desde un tramo inicial no vacío, 3 399 reservas finales y 417 filas posteriores de índice al menos dos sin reserva final. Se comprobaron además 328 713 cortes de (3) y 26 208 inicios de (4).

El control usa masas enteras y elimina los denominadores por multiplicación. Toma igualdad en el umbral, grupos nulos o de una a doce unidades de cálculo, cambios de $m_0$ a ambos lados de los límites y empates entre centros. Incluye palabras sin exigir que la sucesión proceda de una geometría. Comprueba las estimaciones y las ventanas en esos ejemplos, sin reemplazar la prueba ni simular la serie del ideal.

**Dictamen favorable.** No encontré objeciones pendientes.
