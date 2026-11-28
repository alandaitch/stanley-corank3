# Pegado sobre un núcleo común de rango dos o tres

Sean F,U₁,U₂,U₃ conjuntos disjuntos de clases simples ponderadas, con pesos enteros positivos.
Su unión tiene rango tres. Permitimos U₃ vacío para dos brazos.
Toda pareja que toca dos brazos diferentes determina una recta ordinaria.
Es decir, su recta tiene exactamente dos clases, incluso contando F.
Dentro de F∪Uᵢ permitimos rectas arbitrarias.
Escribimos C=w(F)>0, Tᵢ=w(Uᵢ) y W=C+ΣTᵢ.

## Hipótesis sobre los certificados locales

Un certificado es un ideal monomial finito de orden inferior.
Su histograma por grados debe realizar el h-vector del dual.
Sus maximales deben tener grado igual a la masa total menos tres.
Usamos exponentes desde cero. Una caja de anchos (X,Y,Z) admite exponentes estrictamente menores.

Si F tiene rango tres, fijamos un único certificado I₀ para F.
Aceptamos también rango dos y escribimos entonces I₀=∅.
Para cada brazo activo fijamos un certificado Iᵢ para F∪Uᵢ.
Los tres ideales usan los mismos nombres y orientaciones de ejes.
El eje i corresponde al brazo i.
Pedimos dos propiedades.

1. La parte de Iᵢ con exponente i ≥Tᵢ es exactamente Tᵢeᵢ+I₀.
2. Ordenamos Uᵢ con prefijos de masas P₀=0,P₁,…,Pₘ=Tᵢ.
   En la franja Pᵤ₋₁≤xᵢ<Pᵤ exigimos xⱼ<C+Tᵢ−Pᵤ para cada j≠i.

Toda pila que elimina Uᵢ por el eje i hasta I₀ cumple ambas condiciones.
Tras el prefijo Pᵤ, las partes de la contracción suman C+Tᵢ−Pᵤ.
Sus cortes son interiores. La pared de ese piso acota ambas coordenadas.
Los demás pisos quedan contenidos por anidamiento.

**Teorema.** Bajo estas hipótesis, la unión tiene un certificado puro.

## Construcción y prueba

Llamamos baja a una coordenada xᵢ<Tᵢ.
Consideramos cuatro regiones según cuántas coordenadas sean bajas.

- Ninguna baja. Incluimos la traslación de I₀ por (T₁,T₂,T₃).
- Una baja, en i. Descontamos Tⱼ en las otras coordenadas y consultamos Iᵢ.
- Dos bajas, en i,j. Sean P,Q los extremos derechos de sus franjas.
  Ponemos R=C+(Tᵢ−P)+(Tⱼ−Q). Incluimos los exponentes con 0≤xₖ−Tₖ<R.
- Tres bajas. Incluimos toda la caja.

Dentro de cada región, decrecer una coordenada preserva la pertenencia.
En la tercera región los extremos P,Q sólo pueden disminuir.
Del núcleo al primer brazo sirve la primera propiedad local y la clausura de Iᵢ.
Al pasar del primer brazo a la región siguiente, Q=Tⱼ.
Entonces R=C+Tᵢ−P. La segunda propiedad local garantiza la inclusión.
La última transición alcanza la caja completa. Resulta un ideal de orden inferior.

Las traslaciones de maximales locales tienen grado W−3.
Todo monomio con a lo sumo una coordenada baja queda dominado por ellas.
Si su dominador local cruza el umbral Tᵢ, usamos la primera propiedad.
Si únicamente empleamos el núcleo, trasladamos directamente sus maximales.
Con dos bajas, el sitio pertenece a la caja de anchos P,Q,Tₖ+R.
Su rincón pertenece a esa región y los anchos suman W.
Con tres bajas tomamos P=Tᵢ y Q=Tⱼ. El tercer ancho vale Tₖ+C.
Ese rincón domina toda la caja baja. Esto demuestra pureza.

## Cálculo del histograma

Escribimos [a]=(1−yᵃ)/(1−y).
Para una geometría N de rango tres y masa W vale

    H_N(y) = y^W/(1−y)^3 · Σ_{S generador} ∏_{v∈S} (y^(−w(v))−1).

En efecto, los independientes del dual son complementos de generadores.
Agrupamos esos generadores por su soporte de clases simples.
En el sumando de una clase presente, sumar selecciones no vacías da y^(−w)−1.
Cuando el soporte no toca algún brazo, las clases ausentes conservan sus factores y^w.

Los soportes que sólo tocan el núcleo contribuyen y^(ΣTᵢ)H_F.
Entendemos H_F=0 cuando el núcleo tiene rango dos.
Los que tocan exactamente el brazo i suman

    y^(Σ_{j≠i} Tⱼ) · (H_{F∪Uᵢ} − y^Tᵢ H_F).

Son exactamente los histogramas de las dos primeras regiones por las propiedades locales.
Para dos brazos, fijamos las primeras clases presentes, de masas a,b.
Sus respectivos prefijos terminan en P,Q.
Esas dos clases forman una recta ordinaria.
El soporte genera precisamente cuando incluye alguna otra clase permitida.
Las clases permitidas adicionales tienen masa R.
El sumando agrupado queda

    y^(Tₖ+P−a+Q−b) [a][b][R].

Coincide con la franja correspondiente de dos coordenadas bajas.
Con tres brazos presentes, cualquier elección genera y F queda libre.
La contribución total es [T₁][T₂][T₃].
Es el histograma de la región restante. Así obtenemos H_N. □

## Seis pesos libres en tres parejas

Supongamos que todas las rectas tienen hasta tres puntos.
Sea F un núcleo de rango tres con masa común b por clase.
Dividimos los puntos restantes en hasta tres grupos de hasta dos elementos.
Las parejas de grupos distintos deben determinar rectas ordinarias.
Entonces los seis pesos exteriores pueden elegirse independientemente.

Fijamos un mismo certificado puro simple de F y dilatamos sus anchos por b.
Esta dilatación da H_F. Se verifica sustituyendo y por yᵇ en la fórmula anterior.
El factor restante [b]³ corresponde al refinamiento de cada celda en b³ celdas.
Toda fila de contracción exclusivamente sobre F admite la proyección del certificado.
En unidades b, cada grupo de contracción mide uno o dos.
Para anchos positivos X,Y del núcleo dilatado, X+Y≤w(F)−b.
El intervalo entero [X/b,(w(F)−Y)/b] contiene dos enteros consecutivos.
Al menos uno es corte, porque dos enteros consecutivos nunca faltan.
Ambos candidatos son interiores al total.

Para una pareja exterior p,q, sea sₚ el número de pares de F colineales con p.
Elegimos primero p con sₚ≤s_q.
Su contracción tiene un grupo q+δ, donde δ vale cero o b.
Aquí q representa también el peso de la clase.
Ordenamos primero ese grupo, luego individuales de F, finalmente sₚ pares.
Tras eliminar p y q quedan para la fila de q individuales seguidos de s_q pares.
Medidos desde el extremo final, cada corte superior trasladado por q aparece abajo.
En efecto, los cortes faltantes finales corresponden a los sₚ pares finales.
Con s_q≥sₚ todos esos cortes faltan también arriba.
Todo corte superior es al menos b≥δ, y todo corte propio trasladado sigue siendo propio.
Así se anidan ambas filas para cualquier elección de los pesos exteriores.
Para un único exterior basta la última fila.
Aplicando el teorema quedan cubiertos los tres grupos. □

Una variante permite grupos con arbitrarios puntos exteriores mutuamente ordinarios.
Eliminamos sus puntos por sₚ creciente.
En cada fila, los exteriores posteriores son individuales y conservan su orden de eliminación.
Ubicamos esos individuales antes de todos los grupos de F.
En la fila inferior el siguiente exterior aparece primero.
Suprimir su masa alinea todos los cortes entre exteriores.
Tras esos individuales se aplica la misma inclusión de cortes finales de F.
Cada brazo puede elegir esta variante o la construcción para dos puntos con interacción.

## Controles

- `rev_nucleo_comun.py` genera geometrías mediante conjuntos de rectas con parejas disjuntas.
  Busca las pilas locales directamente y enumera las cajas globales.
  Compara su histograma con el cálculo independiente mediante todas las rectas.
- `rev_nucleo_comun.log` registra 180 construcciones y 829.759 monomios.
  Hay 45 casos por combinación de rango del núcleo y cantidad de brazos.
  Incluyen 45 pegados sobre rectas con dos brazos, independientes del código del coordinador.
- No se exige que las pilas locales ordenen F igual entre sí.
  Sí se exige que expongan el mismo ideal cuando F tiene rango tres.

## Un brazo entero con caminos excepcionales

El núcleo F sigue siendo homogéneo, de rango tres, con rectas de hasta tres clases.
Las rectas del espacio completo contienen hasta tres clases.
Suponemos que ningún triple se compone enteramente de excepcionales.
Sobre los excepcionales dibujamos las parejas contenidas en triples.
Supongamos que ese grafo es una unión disjunta de caminos.
Recorremos cada camino de extremo a extremo, concatenando los recorridos.
Definimos sₚ como antes, usando solamente los pares de F sobre rectas por p.

**Proposición.** En cada transición p→q basta pedir w_q≥b o bien sₚ≤s_q.
Esta pila expone cualquier certificado simple dilatado previamente fijado para F.
En particular, todos los pesos excepcionales pueden elegirse independientemente en [b,∞).
El primero también admite pesos menores.

**Demostración.** En la fila de p ponemos los excepcionales posteriores en orden inverso.
Después ponemos los individuales de F y finalmente los sₚ pares.
Si p tiene vecino posterior, necesariamente es el siguiente excepcional q.
Sumamos al grupo q el peso b de su único compañero del fondo.
Así representamos fielmente todas las partes de la contracción.

Para comparar p→q, sea V la suma de los pesos posteriores a q.
Los cortes superiores estrictamente previos a V aparecen idénticos abajo.
En efecto, el posible grupo modificado está último entre los excepcionales.
Si V es corte superior, también aparece abajo, inmediatamente antes de q.
Si V=0, queda fuera de la lista de cortes propios.

Los demás cortes superiores tienen forma V+jb, con 1≤j<|F|.
Abajo se consideran los cortes V+w_q+jb.
Los faltantes, para j≥1, corresponden precisamente a

    j = |F|−1, |F|−3, …, |F|−(2sₚ−1).

Esto vale incluso cuando b se adjunta al grupo q.
En efecto, sólo se pierde entonces la frontera j=0.
Si sₚ≤s_q, ningún j presente arriba falta abajo.
Si falta j, nuestra hipótesis obliga w_q≥b.
Entonces también sirve el corte V+w_q+(j−1)b.
Para j≥2, la lista de ausentes carece de índices consecutivos.
Si falta j=1, necesariamente todo F forma pares en la contracción por p.
Por lo tanto q queda individual y la frontera j=0 existe.
Es interior, pues w_q>0 y F tiene masa positiva.
En todos los casos encontramos un corte dentro de la ventana superior de anchura w_q.
La última contracción contiene la proyección del núcleo por el argumento anterior. □

Los tres brazos del teorema pueden emplear esta construcción independientemente.
La hipótesis sobre las parejas cruzadas sigue siendo necesaria para ese pegado.
