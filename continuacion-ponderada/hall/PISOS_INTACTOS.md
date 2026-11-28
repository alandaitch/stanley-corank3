# Un rectángulo de monomios maximales en una matroide simple

Sea $G$ un espacio lineal simple de rango tres sobre $N$ puntos.
Supongamos que cada recta tiene hasta $H$ puntos.
Para $N$ grande, el certificado D′ tiene un rectángulo de monomios maximales.
Su ancho crece linealmente con $N$ y su altura puede fijarse arbitrariamente.

Más precisamente, pongamos
$$ A_0=\frac{N-1}{H(H-1)}-2H-3. $$
Para cada altura entera $C\ge1$ con $C\le N-H$, podemos elegir el certificado siguiente.
Para $0\le y<C$ y $0\le x<A_0-C$ contiene el monomio
$$ x_1^x x_2^y x_3^{N-3-x-y}. $$
Sólo consideramos exponentes enteros no negativos.

**Prueba.** Usamos las filas de D′ del informe principal.
Hay $K$ filas de longitud $k=N-K$ y una por longitud menor positiva.
Aquí $K\le H$ es una longitud máxima y $J\le H-2$ la cantidad de niveles.
En cada ronda, $f_0\ge\cdots\ge f_p$ son las filas mayores disponibles.
El pago regular de nivel $i$ vale $u_i=\min(k,f_p+p-i)$.
Un nivel regular distinto del primero consume una fila $f_i$.
El primero consume $f_0,f_1$ y realiza dos pagos $u_1$.
Cada nivel sale definitivamente a lo sumo una vez.
Por tanto, a lo sumo $J+1$ filas se retiran como reservas de salidas.

Cada diferencia $f_i-u_i$ es menor o igual que $J+1$.
En efecto, para $f_i>u_i$ hay $f_i-f_p-1$ longitudes estrictamente intermedias.
Sólo $p-i-1$ pueden estar libres.
Ninguna faltante pudo salir regularmente mientras sobrevivía la fila mayor $f_i$.
Por tanto, cada unidad del exceso requiere una reserva previa distinta.
En la primera fila de cada ronda hay un exceso adicional $u_0-u_1\le1$.
Así el desperdicio por filas regulares, sumando todas ellas, vale hasta $(J+2)N$.
El desperdicio por las reservas vale hasta $(J+1)N$, pues cada fila mide hasta $N$.
Entre ambos causan hasta $(2J+3)N$ de desperdicio.

Sea $B$ la cantidad de rectas secundarias, excluyendo una máxima.
El área final libre más el desperdicio acumulado vale $B$.
Esto sigue de la identidad de área del tablero tras pagar todas las necesidades.
Como cada fila mide hasta $N$, quedan al menos $B/N-(2J+3)$ filas enteras libres.
Cada pareja determina una recta única; por eso $B+1\ge N(N-1)/(H(H-1))$.
La cantidad de filas libres supera $A_0$ con la cota indicada.

Al iniciar las composiciones, toda cadena usa un ladrillo de tamaño uno más su longitud.
Ese ladrillo consume exactamente tantas filas asignadas como su propio tamaño.
El resto de la anchura inicial consiste en unidades, una por fila libre.
Situemos todas esas unidades al comienzo de la primera composición.
Cualquier transición modifica exclusivamente los ladrillos, o elimina una unidad.
Luego el prefijo inicial conserva por lo menos $A_0-s+1$ unidades en el piso $s$.
Cada entero positivo de ese prefijo da un corte, salvo el ancho completo.
Si el prefijo ocupa toda la composición, sólo se pierde ese último corte.
Para $s=y+1\le C$, todo $x<A_0-C$ proporciona el corte propio $x+1$.
El maximal correspondiente tiene las tres coordenadas afirmadas. □

## Puntos con peso libre sobre un fondo simple de incidencia arbitraria

Fijemos una matroide ponderada $P$.
Agreguemos $r$ puntos unitarios cuyo espacio lineal contiene rectas de hasta $H$ puntos.
Supongamos ordinarias todas las rectas que contienen puntos de ambos conjuntos.
Para todo $r$ suficientemente grande, el dual tiene un certificado puro.
El umbral puede depender de $P,H$, sin depender de las incidencias unitarias.

**Prueba.** Construimos un espacio simple auxiliar sobre $N=r+w(P)$ puntos.
Conservamos únicamente las rectas no ordinarias internas al fondo unitario.
Todos los demás puntos son genéricos y todos los pares restantes, ordinarios.
Sus pérdidas en cualquier grado son exactamente las de esas rectas no ordinarias.

Usamos su certificado con el rectángulo anterior.
Dentro de éste colocamos las construcciones de [panales](PANALES_GENERICOS.md).
Fijemos un entero $t>8H(H-1)$.
Para cada punto ponderado $p$, dividimos $r$ en $t$ enteros casi iguales.
El primer sumando recibe un grafo con $d_p$ caras.
Los demás reciben grafos con una sola cara.
Cada grafo obtiene exactamente tantas raíces como indica su sumando.
Los arcos de todos ellos suman $r+d_p-1$, como antes.

El ancho de cada grafo cabe en $r/t+O_{P,H}(1)$.
Su altura queda acotada independientemente de $r$.
Los disponemos en franjas sucesivas con las separaciones originales.
También separamos los generadores de rectas viejas de masa al menos tres.
Por tanto, cabe todo en un rectángulo de altura constante $C$.
Por la elección de $t$, su ancho es menor que $A_0-C$ para $r$ grande.
Dejemos además margen $4K+4$ en ambos ejes, con $K$ fijo superior a todas las masas lineales.
Este margen incluye todos los múltiplos superiores de cualquier generador prohibido.

Las pérdidas del fondo y las producidas aquí son disjuntas en cada grado.
En efecto, todos los múltiplos de cualquier generador, hasta la cima, pertenecen al ideal auxiliar.
Para probar pureza, basta verificar los padres de los monomios recién prohibidos.
Cualquier múltiplo de grado superior de cualquiera de esos padres tiene abscisas dentro del margen.
Todos pertenecen entonces al ideal auxiliar.
El argumento local de las estrellas proporciona un sucesor permitido dentro del mismo ideal.
Todo monomio restante que carece de un sucesor recién prohibido conserva su prolongación anterior.
Así se mantienen el histograma requerido y la pureza. □

El caso de secantes que mezclan los dos conjuntos requiere una construcción adicional.

## Rectas que mezclan los dos conjuntos

La [construcción por fusiones](../geometry/PANALES_CON_RECTAS_MIXTAS.md) admite esas incidencias.

**Corolario.** Fijemos el núcleo ponderado de rango tres y dos parámetros $H,G\ge3$.
Las rectas sin puntos antiguos tienen longitud hasta $H$.
Todas las rectas que tocan el núcleo tienen masa hasta $G$.
Existe una constante $C_P$, dependiente solamente del núcleo, para la cual basta
$$r\ge C_P\,(H^4G+H^2G^2).$$

**Prueba.** Volvemos a crear $r+w(P)$ puntos simples auxiliares.
Sólo preservamos las rectas no ordinarias que carecen de puntos antiguos.
Completar los pares restantes da un espacio lineal genuino.
Para $r$ en el rango indicado tiene rango tres.
Por ejemplo, existen pares formados con dos puntos artificiales.
Estas parejas son ordinarias, y existen terceros puntos ajenos.

Cada recta que enlaza varios puntos antiguos recibe un generador aislado.
Usamos su masa definitiva, incluyendo las unidades que hayan sido agregadas sobre ella.
Para cada $p$, excluimos de su panal las unidades situadas en esas rectas.
Quedan $r_p\ge r-d_pG$ unidades.
Las demás rectas que pasan por $p$ particionan esas unidades en grupos.
Sus tamaños $h$ satisfacen $1\le h\le G$.

Elijamos un tamaño $b$ que maximice la masa total de sus grupos.
Hay hasta $G$ tamaños, luego disponemos de al menos $r_p/G$ unidades de ese tipo.
Reservemos $t=16H^2$ componentes por punto antiguo.
Una tiene $d_p$ caras y cada componente adicional tiene una sola cara.
La construcción por fusiones emplea lados gruesos de longitud entre $20G$ y $25G+3$.
Podemos imponer sus congruencias módulo $b$ dentro de este rango, ampliándolo por una constante.
Así, cada parte fija necesita $O_P(G)$ unidades del tamaño elegido.
Por tanto $r\ge C_PH^2G^2$ garantiza el inventario requerido para todas las componentes.
Las colas reciben grupos completos, asignados sucesivamente a la componente más liviana.
Después de asignarlos, cada componente ocupa hasta $r_p/t+O_P(G)$ de ancho.
La diferencia entre la mayor y menor carga queda limitada por $O_P(G)$.
Cada componente tiene altura $O_P(G)$, y las separaciones requieren $O(G)$.

Las franjas juntas usan altura $C=O_P(H^2G)$; las rectas individuales agregan $O_P(G)$.
Dejamos margen $5G+5$ en ambas direcciones.
Por el primer teorema, el ancho disponible alcanza
$(N-1)/H(H-1)-2H-3-C$.
La cota $r\ge C_PH^4G$ lo vuelve superior a $r/t+O_P(G)$.
También garantiza $C\le N-H$ para los pisos requeridos.

La construcción fusionada realiza exactamente las pérdidas correspondientes a las rectas tocadas por el núcleo.
Ningún nuevo cono alcanza pérdidas exteriores al rectángulo protegido.
Cada padre afectado queda a distancia $O(G)$ de sus nuevos vértices.
Todas sus prolongaciones se examinan por la misma prueba local de franjas.
Las pérdidas del espacio auxiliar completan la fórmula geométrica del numerador.
Se obtienen el grado común y el vector pedido. □

El [control de pisos](pisos_intactos.py) reconstruyó 1.099.118 maximales protegidos.
Usó 36 espacios afines densos y sesenta espacios racionales. [Registro](pisos_intactos.log).
El [control combinado](rev_fusiones_panales.py) construyó 36 panales en seis espacios.
Los fondos aportaron 53.785 rectas no ordinarias. Los centros aportaron 72.881 grupos.
Las erosiones reprodujeron 1.871.947 monomios, incluyendo secantes con dos puntos antiguos. [Registro](rev_fusiones_panales.log).

La [auditoría independiente](../local/rev_pisos_intactos.py) reconstruyó 34 espacios de hasta 750 puntos.
Contó 10.143 filas libres y comprobó 5.420 maximales del rectángulo. [Registro](../local/rev_pisos_intactos.log).
