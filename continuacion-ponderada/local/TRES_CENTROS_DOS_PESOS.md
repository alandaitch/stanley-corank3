# Tres centros independientes y dos multiplicidades exteriores

**Teorema.** Sean tres centros independientes sobre un núcleo uniforme de rango tres.
Cada recta larga contiene exactamente un centro y dos puntos del núcleo.
Los exteriores tienen pesos en un conjunto de dos enteros positivos, b≤A.
Los centros tienen tres pesos enteros positivos arbitrarios.
Entonces el vector h del dual admite un ideal puro.

Usamos el pegado cúbico de CUBO.md.
Para cada centro, su contracción sobre el núcleo agrupa sus parejas exteriores.
Toda arista de su matching representa uno de esos grupos dobles.
Las demás partes son individuales.
Los tres centros generan una base y ninguna recta entre ellos contiene exteriores.
Por tanto, basta alojar un ideal del núcleo en tres escaleras, una por proyección.
Los demás diagramas del cubo son los intervalos de longitud W y el punto tridimensional inferior.
Sus proyecciones están contenidas por construcción.
Las regiones con hasta dos coordenadas bajas tienen maximales del grado final.
La región con tres coordenadas bajas se extiende a un intervalo positivo.
La identidad por soportes generadores de CUBO.md completa el pegado.

**Emparejamientos auxiliares.** Denotemos por H una masa A y por L una masa b.
Inicialmente consideramos A>b y por lo menos tres masas H.
Los casos restantes se justifican al final.
Completamos cada matching mediante aristas virtuales hasta un emparejamiento perfecto.
Cuando hay un número impar de exteriores, añadimos antes un punto O de peso cero.
Cada color puede emparejarlo con un punto diferente.
Los pares virtuales sólo servirán para elegir órdenes.
En la escalera efectiva los deshacemos, añadiendo los cortes interiores pertinentes.
Suprimir O solamente elimina repeticiones.
La construcción sólo usa los pesos de los grupos de cada color.
Cada grupo elegido puede asignarse a una pareja verdadera o auxiliar del mismo tipo.
Sólo el primer color prescribe la lista de puntos que realiza el ideal uniforme.

**Ventanas.** Sean 2m las posiciones, incluyendo O cuando corresponde.
Sea w_i su peso, P_i la suma hasta i, y W el total.
La lista empieza y termina con H. Luego w_1=w_(2m)=A.
El primer color agrupa posiciones consecutivas (1,2),(3,4), etcétera.
Su pared XZ tiene cortes S_j=P_(2j), para 1≤j<m.
Sean B_j,C_j los cortes parciales de los otros colores, en orientación directa.
B corresponde a (X,Y) y C corresponde a (Y,Z).
Basta verificar las siguientes desigualdades.
$$
0\le B_j-S_j\le A-w_{2j},\qquad
0\le S_j-C_j\le A-w_{2j+1}.
\tag{1}
$$
En efecto, las cajas uniformes tienen anchuras (P_i,P_k−P_i,W−P_k) para i<k.
Suprimimos antes el auxiliar nulo y conservamos solamente cajas positivas.
La pared XZ necesita un corte en [P_i,P_k].
Entre dos prefijos reales distintos aparece una frontera entre partes consecutivas.
Puede coincidir con alguno de los extremos.
La pared XY necesita un corte en [P_i,P_i+W−P_k].
Los dos prefijos que terminan dentro de la pareja j valen P_(2j−1),P_(2j).
Por (1), B_j pertenece a ambos intervalos de anchura A.
Si quedan dos puntos reales después de P_i, el índice j es interior.
Como W−P_k≥A, la caja cabe.
Para YZ invertimos la lista y los cortes C.
El argumento se repite, con prefijos finales y la cota inferior de (1).
Todas las partes auxiliares tienen al menos un punto real.
Así, cada corte usado es propio, incluso después de suprimir O.
La fórmula uniforme se demuestra directamente en CICLOS_DE_DOS_CENTROS.md.

**Bloque regular.** El primer color aporta dos parejas consecutivas, HL y LH.
En la lista puntual esto da H,L,L,H.
El color B puede conservarlas o reemplazarlas por HH,LL, en ese orden.
El color C puede conservarlas o reemplazarlas por LL,HH.
Ambos colores hacen su elección independientemente.
En la frontera central, los dos desfases valen cero o A−b.
Los dos puntos vecinos pesan b; por tanto se cumple (1).
En los extremos los tres colores recuperan la misma suma.
Estos bloques pueden concatenarse.
Un grupo HH o LL común también constituye un bloque con desfase cero.

**Cantidad exterior par.** Sea x la cantidad de pares HL de cada matching.
Para XZ elegimos un matching de x máximo.
Los otros dos valores son x−2r y x−2s, por paridad de las cantidades totales.
Tomemos k=max(r,s) bloques regulares. Hay suficientes pares HL, pues 2k≤x.
En r bloques B hace el reemplazo. En s bloques C hace el suyo.
Quedan parejas de cada tipo iguales en los tres colores.
Los bloques rellenados tienen las cantidades exigidas de todos los tipos.
Cada cambio de dos mixtos aumenta una unidad los grupos HH y LL.
Ordenemos los grupos neutrales restantes antes de los bloques, poniendo primero un pesado.
Si existen grupos LL, podemos insertarlos dentro del primer bloque entre HL y LH.
Los desfases persisten sobre sus cortes y sus dos extremos pesan b.
Si no hay bloques, quedan tres composiciones idénticas.
Como hay al menos tres puntos H, dos grupos distintos contienen alguno.
Usemos esos grupos para comenzar y terminar con H.
Los LL intermedios se insertan donde se desee.
Así obtenemos (1) con las condiciones exteriores.

**Cantidad exterior impar.** Contemos en x solamente los pares HL sin O.
Elegimos otra vez el mayor x para XZ.
Quitemos k=max(0,⌊(x−3)/2⌋) bloques regulares.
El primer color usa dos pares HL en cada bloque.
Cada otro usa primero dos HL mientras alcancen.
Después usa un HH y un LL por bloque.
Demostremos que sus parejas alcanzan.
Si le faltan HL, después de los k pasos tendría cero o un HL.
Tiene además una sola pareja con O.
Después de retirar 2k puntos de cada masa, quedan al menos tres de cada especie.
En efecto, si k>0, cada cantidad inicial es al menos x≥2k+3.
Deduciendo el singleton y el mixto residual aún queda cantidad no negativa.
Por paridad quedan pares de cada especie.
Esto demuestra la disponibilidad de todas las elecciones.

Tras retirar los bloques, cada color tiene a lo sumo cuatro pares HL.
Eliminemos tantos HH comunes como podamos, preservando al menos tres pesados.
Si se agotan en algún color, allí todos los pesados están en mixtos o con O.
Por tanto restan a lo sumo cinco pesados.
Si opera el mínimo de tres, quedan tres o cuatro.
Análogamente, eliminemos LL comunes preservando al menos tres livianos, si inicialmente alcanzaban.
Quedan a lo sumo cinco livianos y al menos uno.
Las reducciones preservan el orden entre las cantidades de pares HL del primer color y los otros.
En efecto, un color usa dos HL en cada paso hasta llegar a cero o uno.
Al primer color le quedan entre tres y cuatro cuando k>0.

**Certificado finito.** Sean h,l las cantidades residuales.
Sólo se requieren 3≤h≤5, 1≤l≤5 y h+l impar.
Un perfil queda determinado eligiendo tipo de singleton y número x de parejas HL.
El resto son (h−x−s_H)/2 pares HH y (l−x−s_L)/2 pares LL.
Aquí s_H+s_L=1 y ambos valores son cero o uno.
Las divisiones deben resultar enteras no negativas.
A igualdad de x, la paridad de h determina el singleton.
Por eso dos perfiles con igual x coinciden.
Al tomar las ternas no ordenadas con repetición resultan 134 posibilidades.
impar_binario.cert.json contiene tres órdenes explícitos para cada una.
Incluyen la orientación de ambas posiciones de cada pareja del primer color.
Cada palabra exterior empieza y termina con H.
Para verificar (1) en todos los pesos basta comparar los vectores
$$v(U)=(\#H(U)+\#L(U),\;\#H(U)).$$
Una suma de pesos vale b por la primera coordenada más (A−b) por la segunda.
La comparación por componentes demuestra cada desigualdad para todo A≥b.
impar_binario.py enumera todos los casos y construye cada palabra mediante estas comparaciones exactas.
El certificado es una prueba finita asistida por computadora.

**Restauración.** Insertemos los HH comunes antes del residuo.
Esto preserva (1) y el primer peso sigue siendo A.
El residuo tiene al menos cinco puntos positivos por paridad y sus límites inferiores.
Por tanto tiene al menos tres grupos incluyendo O.
Hay una frontera interior cuyos dos puntos vecinos son positivos.
El único cero puede invalidar a lo sumo una frontera.
Allí ambos desfases de (1) ya están acotados por A−b.
Insertemos todas las parejas LL retiradas en esa frontera, igualmente en los tres colores.
En los cortes nuevos persisten ambos desfases y cada punto interior nuevo pesa b.
Los límites en los extremos originales siguen satisfechos.
Devolvamos los bloques regulares al final, con fronteras comunes.
Todos comienzan y terminan en H. El orden conserva sus dos pesos extremos requeridos.
Esto concluye el caso impar.

**Pocas masas pesadas.** Con una o dos clases pesadas aplicamos TRES_PAREJAS.md.
Sus dos clases mayores tienen como máximo dos pesos excepcionales.
Las restantes pesan b, así que la suma de las dos siguientes es a lo sumo 2b.
Su máximo común divisor vale b cuando todas esas clases pesan b.
La hipótesis de ese teorema se cumple.
Para una sola masa distinta, dividimos por el peso común y usamos el caso exterior unitario.
La dilatación de las paredes unitarias permite cualquier peso de los tres centros. ∎

**Controles.** tres_pesos_binarios.py construye las paredes auténticas y contrasta 390.096 cajas en 672 espacios.
Para 39 espacios reconstruye cada grado del ideal, sumando 23.563.716 monomios.
impar_binario.log registra los 134 certificados residuales.
La revisión separada rev_modulos_binarios.py verifica 3.459.024 ventanas en 39.132 ternas pares.
rev_tres_masas_y_binario_impar.py verifica independientemente los 134 residuos impares.
Compara las dos especializaciones extremas y prueba cada frontera elegida para insertar grupos LL.
