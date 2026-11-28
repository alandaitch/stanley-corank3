# Dos centros y componentes alternantes con multiplicidades independientes

**Teorema.** Sean p,q dos puntos de un espacio lineal simple de rango tres.
Toda recta larga diferente de pq tiene forma pxy o qxy, con x,y exteriores.
La recta pq puede contener cualquier cantidad de puntos adicionales.
Las multiplicidades de todos los puntos son enteros positivos arbitrarios.
El vector h del dual admite un ideal de orden puro.

Primero supongamos que pq solamente contiene sus dos centros.
Los exteriores forman un núcleo uniforme de rango tres cuando hay al menos tres.
Sus rectas por cada centro determinan un matching, o emparejamiento.
Pintamos de rojo los pares por p, y de azul los pares por q.
Los pares no pintados conservan su recta ordinaria.
Cada componente del grafo es un ciclo par, un camino o un vértice aislado.

**Completar las componentes.** Un camino tiene dos incidencias de colores faltantes en sus extremos.
Si coinciden los colores, agregamos una arista de ese color entre ambos extremos.
Si difieren, agregamos un vértice auxiliar de peso cero y dos aristas.
El mismo procedimiento sirve para un vértice aislado.
Aceptamos dos aristas diferentes sobre un mismo par en esta construcción auxiliar.
Resulta un ciclo par alternante en cada componente.
Ninguna arista auxiliar modifica la incidencia original.

**Orden común del núcleo.** En cada ciclo pongamos último un punto de peso máximo.
Orientemos el ciclo para que su arista de cierre sea roja.
Así, las parejas azules ocupan las posiciones (1,2),(3,4), etcétera.
Las rojas ocupan (última,1),(2,3),(4,5), etcétera.
Concatenemos los ciclos, dejando último uno que contenga un máximo global M.
Suprimamos los puntos de peso cero al formar la lista exterior real.
Sean P_i sus sumas parciales, W su peso total, y m su longitud.
Entonces W−P_(m−1)=M.

Tomemos cajas con anchuras (P_i,P_j−P_i,W−P_j), para 1≤i<j<m.
Todas tienen suma W. Sus máximos tienen grado W−3.
La unión constituye el ideal uniforme ponderado.
En efecto, fijemos las coordenadas extremas x,z.
Hay índices únicos s,t con P_(s−1)≤x<P_s y W−P_t≤z<W−P_(t−1).
El mejor corte izquierdo es s; el mejor derecho es t−1.
La altura central resulta P_(t−1)−P_s cuando t≥s+2.
Los restantes extremos dan columnas vacías.
Al invertir grados, esta columna contribuye [w_s][w_t][P_(t−1)−P_s].
Usamos [a]=1+T+⋯+T^(a−1).
Los términos de cada columna ya incluyen todos los x,z de su rectángulo.
La misma expresión resulta directamente de los soportes generadores.
En el numerador por soportes generadores, fijemos menor s y mayor t.
Las clases internas deben tocarse al menos una vez.
Las exteriores a [s,t] están ausentes y aportan la potencia de sus pesos.
Las elecciones de clases internas aportan 1−T^(P_(t−1)−P_s).
Los extremos aportan (1−T^w_s)(1−T^w_t).
Al dividir por (1−T)^3 y revertir en grado W−3 obtenemos la misma suma.

**Pared azul.** Ordenemos sus grupos siguiendo los pares azules de cada ciclo.
Una escalera de grupos tiene cajas de anchuras (c,W−c), para cada corte propio c.
Eventualmente deshacemos las aristas auxiliares y descartamos grupos vacíos.
Cada corte entre parejas conserva su valor.
La proyección XZ de cualquier caja cabe si existe c en [P_i,P_j].
Entre dos sumas parciales reales consecutivas hay un corte entre parejas o en sus extremos.
En efecto, al recorrer las fronteras auxiliares, sólo se omiten posiciones impares aisladas.
El intervalo queda estrictamente entre 0 y W cuando 1≤i<j<m.
Por eso, el corte encontrado es propio.

**Pared roja.** Dentro de cada ciclo, su primer grupo contiene el último y primer punto.
Siguen los pares rojos internos, desde el comienzo del ciclo.
Sean u el peso del último punto y T_r la suma local hasta r.
Para r impar aparece un corte de valor u+T_r, sumado al peso precedente.
Para r par interior usamos u+T_(r−1).
Como el punto r pesa a lo sumo u, este corte alcanza T_r.
En ambos casos excede T_r en una cantidad entre cero y u≤M.
En fronteras entre componentes usamos el corte de la propia frontera.
Para 1≤i≤m−2 quedan al menos dos masas positivas después del corte P_i.
En el ciclo final, el corte elegido por esta regla es estrictamente menor que W.
El único corte local impar que alcanza W estaría inmediatamente antes del último vértice.
Allí quedaría solamente una masa positiva.
Para r par interior, el corte impar anterior tampoco alcanza W.
La regla produce así un corte propio en [P_i,P_i+M].
Como W−P_j≥M, queda dentro de [P_i,P_i+W−P_j].
Esto incluye la proyección XY en la pared roja.
Deshacer parejas auxiliares solamente incorpora cortes.

**Construcción del ideal completo.** Sean a,b los pesos de p,q, respectivamente.
La pared roja corresponde al plano XY y la azul al plano XZ.
En la región y≥b, z≥a, trasladamos el núcleo uniforme por (0,b,a).
Para y≥b, z<a, colocamos la pared roja trasladada por (0,b,0).
Para y<b, z≥a, colocamos la azul trasladada por (0,0,a).
En y<b, z<a permitimos exactamente 0≤x<W.
Las proyecciones probadas aseguran cierre por divisores.
La sección común contiene cada proyección de las paredes, pues x<W.
Cada una de las cuatro regiones se cubre por cajas con anchuras totales W+a+b.
En las paredes, ambas dimensiones suman W antes del traslado.
La caja de la región inferior tiene anchuras (W,b,a).
Luego cada maximal tiene grado W+a+b−3.

La separación por soportes que tocan ninguna, una o ambas anclas da su polinomio.
Con ninguna ancla aparece T^(a+b)H_núcleo.
Con p solamente aparece T^b[a]H_roja, pues la contracción agrupa sus parejas.
Con q solamente aparece T^a[b]H_azul.
Con ambas aparece [a][b][W], pues pq no contiene exteriores.
Una escalera para cualquier composición ponderada realiza la contracción de rango dos.
Para comprobarlo, fijemos su primera coordenada dentro de la parte s.
La segunda alcanza W−P_s en anchura.
El grado inverso aporta [w_s][W−P_s].
Cada soporte generador tiene una única primera clase s y toca alguna posterior.
La fórmula por soportes entrega exactamente esa suma inversa.
Así las cuatro regiones reproducen el vector h requerido. ∎

**Núcleo pequeño.** Con un exterior, p,q y él forman una base.
El producto de sus tres intervalos da el ideal.
Con dos exteriores y ninguna triple, sirve la construcción uniforme de cuatro puntos.
Si hay una triple, el cuarto punto es un coloop de la simplificación.
El producto entre su intervalo y la escalera de la triple realiza el polinomio.

**Agregar toda la recta pq.** Sean z_1,…,z_s puntos adicionales sobre pq.
Sus multiplicidades son arbitrarias.
Fuera de pq todos sus grupos son puntos individuales.

En el cubo construido, la proyección XY queda cubierta por dos tipos de cajas.
Las cajas centrales proyectan dentro de la pared roja trasladada verticalmente por b.
Esta pared aporta los rectángulos (c,b+W−c) para sus cortes rojos c.
Los demás proyectan dentro de (W,b).
Por tanto, la sección XY completa reproduce una escalera explícita.
Sus grupos son los rojos seguidos por q.

Contraer z_1 deja el grupo pq, de peso a+b, y todos los exteriores individuales.
Refinemos cada grupo rojo en sus puntos individuales, en cualquier orden.
Dejemos el grupo pq último.
Entre los cortes aparecen cada c rojo y también W.
La nueva escalera tiene rectángulos (c,W+a+b−c); todos dominan sus correspondientes anteriores.
Su corte W también domina (W,b).
Luego esta escalera contiene toda la proyección XY.

Para agregar una clase z de peso d, traslademos arriba el ideal anterior en d.
Coloquemos abajo d pisos de la escalera correspondiente a la contracción.
La inclusión proyectada garantiza cierre.
Los máximos inferiores suman, en anchuras, el peso total nuevo.
Los superiores también, por inducción. Todos alcanzan el mismo grado.
Clasificar los soportes generadores según toquen z da la identidad usual:
el ideal superior aporta T^d H_anterior y el inferior aporta [d]H_contracción.
Esto demuestra el paso de eliminación y contracción.

La proyección XY resultante coincide con la escalera inferior.
Al incorporar z_2, los cortes exteriores conservan todos sus valores, incluido W.
Sólo aumenta la última parte por el peso del punto previamente añadido.
Así crece cada segunda coordenada disponible en las cajas de la escalera.
Iterando probamos el teorema para cualquier cantidad de puntos sobre pq. ∎

Para menos de tres exteriores, el espacio completo está cubierto por dos rectas.
También se puede iniciar el pegado anterior con el caso uniforme pequeño.
Cuando hay dos exteriores sobre una triple con p, su contracción roja tiene un grupo.
En ese caso su pared roja está vacía, y la proyección queda en (W,b).
La pared azul y la caja inferior cubren todo el ideal con sus grados correctos.
Con un exterior, el espacio es suma directa de una recta y ese punto.

**Controles.** ciclos_dos_centros.py comprueba las incidencias, las proyecciones y cada grado del ideal unido.
Su registro incluye 145 espacios, 367 componentes y 5.119.629 monomios.
Con la recta ampliada verifica 224 incorporaciones y 5.107.423 monomios adicionales.
La revisión independiente rev_dos_colores_centros.py comprueba 108.057 cajas en 580 espacios.
rev_recta_extra_dos.py comprueba separadamente 757.846 sitios con 180 órdenes.
