# Revisión del criterio de torres por longitudes

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen.** [TORRES](TORRES.md) y [CAMBIO_OD](CAMBIO_OD.md) pasan por lectura. Revisé el costo de separar los saltos, el cambio de algoritmo y las cotas de densidad. Es un control analítico, sin enumeración de casos.

## Incidencias y densidad

En [TORRES](TORRES.md), e cuenta sólo remanentes. La comparación con la recta máxima de Q sigue siendo válida. Las rectas excluidas por cada marcado dan k incidencias antes de descartar clases de un punto, y la recta de los marcados da a lo sumo $u_0$. Por tanto se pierden $O(u^2)$ incidencias frente al conteo $K(W-K)$. Tras dividir la desigualdad de Cauchy por $u^6$, cualquier límite de $K/u$ tiene cuadrado a lo sumo uno porque $W/u^2\to\gamma>0$. El aporte de pares ordenados en rectas descartadas es $O(u^3)$. La suma de cuadrados en las remanentes, dividida por $u^4$, tiende a $\gamma^2$. Se obtiene $\gamma\le1$, y una fracción positiva de las remanentes alcanza $\gamma u/2$. En particular hay un prefijo lineal de niveles que no salen durante ninguna cantidad fija de rondas.

## Desplazamiento de los saltos

El intercambio de dos inserciones consecutivas conserva el conjunto final ocupado y por tanto la suma de los desplazamientos. Al insertar los segmentos iniciales por marcado, numerar los lugares todavía libres desde abajo permite enviar el pedido de valor x al lugar de índice x. Esto cuesta a lo sumo el número de pedidos de marcados anteriores, pues los pedidos propios son distintos y esa asignación usa índices distintos. La regla de primer lugar libre no gasta más. Sumando, cada producto de tamaños de dos segmentos se cobra una vez.

En el resto de los pedidos la separación diverge uniformemente para cada $\varepsilon$ fijo. Cada intervalo de longitud $O(u)$ contiene $o(u)$ de esos pedidos, dado que r es fijo. Cada racha final de lugares ocupados contiene tanto el origen como el destino de cualquier pedido que termina en ella, pues un salto sólo atraviesa posiciones ocupadas. Se puede sumar la cota $o(u)$ multiplicada por la longitud de cada racha, ya que la suma de longitudes es $O(u)$. El costo extra es $o(u^2)$, incluso si los segmentos iniciales están lejos del origen. Esto justifica el coeficiente B. Para el conteo local en Z se amplía el intervalo por el máximo desplazamiento $O(u)$ y se suman a lo sumo $(l+r\varepsilon+o(1))u$ pedidos de los segmentos iniciales. Al bajar $\varepsilon$ se obtiene el coeficiente l.

Cerca de k, cada salto original $z_c\ge k/2$ dista del siguiente al menos $k/(2K)$. Asimismo $k-z_1\ge k/K$ por la cantidad de rayos necesarios para cubrir k puntos. Por ello una racha que alcanzara $k-1$ sólo tendría $O(1)$ pedidos y debería contener uno a distancia $\Omega(u)$ de ese extremo, imposible. Si $u_0=0$ queda una única fila de longitud $k-1$, de modo que cambiar el tope inicial no permite empates indebidos. La capacidad en el piso k es cero tanto en el tablero de filas como en el de MT.

## Primeras rondas y costos

En las C rondas comprimidas cada pago regular alcanza $k-O_C(u)$. Todo nivel que ya hizo un pago semejante tiene $\beta_i=\Omega(u)$ por $E_i\le K\beta_i$. Para el descenso tras cada ronda basta restar a la diferencia anterior de demandas a lo sumo uno por ronda. Las salidas de la primera ronda tienen demandas originales estrictamente decrecientes. En rondas posteriores, la separación de dos pedidos consecutivos es al menos $\beta_i-C$ si i es el primero. En particular, una vez que un pedido no alcanza su oferta, tampoco la alcanzan los siguientes. Las filas de los índices correspondientes son testigos distintos de la factibilidad simultánea.

En la primera ronda se puede analizar el costo procesando las salidas en orden creciente por intercambio. En $[x,w)$, con x inmediatamente después del último lugar libre inferior, cada reserva anterior tuvo pedido al menos x y menor que el pedido actual $\rho$. Al restar $\rho-x$ sólo quedan cargos por huecos originales. La longitud de ese intervalo es $O(u)$ porque contiene únicamente huecos y reservas. De ahí la cota $(l+o(1))u$ por salida. Las demás rondas cuestan en total $O_C(u)$ por separación de los pedidos y porque en el tramo superior de longitud $O_C(u)$ sólo hay $O_C(1)$ huecos o reservas.

Para $i\ge(\sqrt\gamma+\eta)u$ la desigualdad $I^2\le W(f^2+I)$ y $f\le I/((\sqrt\gamma+\eta)u)$ dan $I=O_\eta(u^2)$. Por lo tanto se puede elegir C fijo de modo que $P/u\le\min(j,\sqrt\gamma)+\eta+o(1)$. Esto sigue siendo válido al aumentar C para garantizar el descenso.

## Comparación final

Poniendo $y=P/u$, al dividir los costos por $u^2$ se obtiene como cota superior
$$B+(j-y)l+y^2/2+y(l+j-y)+o(1)=B+jl+jy-y^2/2+o(1).$$
Para $0\le y\le j$ la parte variable es creciente. Usar el límite superior j en vez de suponer convergencia es suficiente porque $J/u\le j+o(1)$. El margen estricto permite elegir $\eta$ y luego C antes de llevar u al infinito. La cota con $l=0$ es a lo sumo $j^2/2\le1/2$.

En las restricciones de planos la varianza permite reemplazar $\sqrt\gamma$ por $\gamma$ en el límite para P, y $j\ge\gamma$ por la concentración en torno a la media. Para cada marcado, aun contando rayos vacíos, la media de los q tamaños es $(\gamma+o(1))q$ y el máximo es q. Para todo $\varepsilon>0$ fijo una fracción positiva supera $(\gamma-\varepsilon)q$, como se ve acotando la suma de los tamaños por separado a ambos lados del umbral. Así se puede usar $d_v=\gamma$. En el caso de dos marcados la cota del costo resulta $3-3\gamma+\gamma^2/2$. Es menor que uno para $\gamma>3-\sqrt5$ en el intervalo permitido.

## Reinicio de D original

En [CAMBIO_OD](CAMBIO_OD.md), tomamos como escala $u=\sqrt e$ con e el número de remanentes de TORRES. Después de T ninguna fila de longitud menor al nuevo tope M se retiró regularmente. Las faltantes son huecos originales o reservas y hay a lo sumo $J-P$ de estas últimas. Si el tope se redujo, M tiene multiplicidad uno, por lo que no se habilitan empates por debajo del tope original. La holgura residual es exactamente la inicial menos el desperdicio de T porque los pagos de nivel uno se cuentan dos veces en ambos tableros.

Para el descenso es suficiente partir de las rondas anteriores válidas y considerar un índice $i\ge2$ con necesidad actual positiva. Todas las rondas anteriores de D pagaron los niveles hasta i. Cada pago inferior a M bajó la diferencia con el nivel precedente en una unidad más el número de obstáculos estrictamente intermedios. Esos intervalos son disjuntos porque los dos extremos se retiran, y el inferior es de multiplicidad uno. Si hubo c de tales pagos, en una de esas rondas con d de ellas todavía pendientes, incluida la misma, hacían falta al menos $(i+1)d$ filas. Como había a lo sumo $i+f_i$, el costo total es al menos $c+(i+1)\binom c2$. De aquí $c\le c_i$ con la definición del lema.

La condición (*) da primero una diferencia actual de al menos uno aun sin contar obstáculos para las salidas. Así se excluye todo cero interior y se puede aplicar la cota de filas de OD. En presencia de salidas, los obstáculos por debajo de la primera fila testigo F son disjuntos de los ya contados en los intervalos regulares. En conjunto proceden de los $h_C$ huecos del reinicio y a lo sumo $P-i$ reservas nuevas. La diferencia excede por tanto el número de obstáculos bajo F. Para cada salida posterior a la primera, el intervalo entre su pedido incluido y el anterior excluido contiene una longitud libre. Los intervalos son disjuntos y quedan bajo F. Esto da la asignación simultánea y valida la inducción desde la primera ronda posterior a T.

En la aplicación, $\beta_i\ge C\gamma u/2$ para todo superviviente, $K\le 2u$ y $h_C+P\le2(r+1)u$ para u grande. Con $C\gamma\ge16(r+2)$ se cumple $\beta_i\ge6K$ y por ello $c_i\le1+\sqrt{2K\beta_i/(i+1)}\le1+\beta_i/3$. El margen restante de $(2/3)\beta_i$ supera $2(r+1)u+C+2$. Esto prueba (*) incluso para los índices pequeños. Los términos de obstáculos de (OD-0) están acotados por $PA+O(u)$, pues hay a lo sumo A obstáculos bajos o saltables por salida y todos los demás sólo cuestan una unidad. Las reservas anteriores se incluyen en A con costo a lo sumo $P(J-P)$ sin contarlas de nuevo.

También verifiqué el ejemplo finito. Al quitar las filas $17,16,15,7$ queda área $\binom{15}2-7=98$ y demanda ponderada $2\cdot10+6=26$. La holgura es 72. Para el índice dos, $c_2=2$ y la diferencia 4 cubre exactamente $1+2+1$. Los pagos finales indicados usan filas disponibles distintas.
