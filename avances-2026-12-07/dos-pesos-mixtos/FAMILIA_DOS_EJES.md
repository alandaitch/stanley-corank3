# Dos rayos iniciales para la inserción por dos ejes

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Una familia con pesos arbitrarios

Sea $N$ simple de rango tres con pesos enteros positivos. Fijamos $f$ de peso libre y llamamos rayos a los grupos que quedan en las rectas por $f$ al suprimir ese punto. En primer lugar suponemos que toda recta de tres puntos o más de $N$ pasa por $f$. Sean $R_1,\ldots,R_m$ sus rayos, con $m\ge2$, de masas $d_i$. Escribimos $s_i=d_1+\cdots+d_i$, $s_0=0$, $Q=N-f$, $D=s_m$.

**Proposición.** Se puede realizar el criterio de [Inserción por dos ejes, §2](INSERCION_DOS_EJES.md) mediante una pila real de $Q$. Además, si
$$
 d_1=d_2=\Lambda=\max_i d_i,\qquad
 \Lambda>2\max_{p\in Q} w_p, \tag{1}
$$
se puede elegir esa pila con las dos propiedades siguientes.

1. Ninguna proyección de su ideal $G$ sobre dos coordenadas cabe en ningún ideal con la serie de la contracción por $f$.
2. No existe **ninguna** pila real de $N$ con $f$ último en el orden de inserción, sea cual sea el orden de los otros puntos.

El segundo punto es intrínseco. El primero se refiere al ideal de partida elegido. El objeto de la familia es distinguir los métodos de construcción. La pureza en haces ya tiene otros argumentos.

### La pila de la restricción

Ordenamos las letras de cada rayo. En el segundo elegimos una primera letra $p$ de peso $a$. El orden físico de todas las letras será
$$
 p,\ R_1,\ R_2\setminus\{p\},\ R_3,\ldots,R_m .
$$
El orden de borrado, que recorre las losas desde $y=0$ hacia arriba, es el de los rayos por índice, uno entero después del otro. En cada rayo se borran las letras en su propio orden. Las comparaciones se hacen en las dos coordenadas restantes $x,z$ con la convención de que un corte $l$ en masa $M$ da el rectángulo $[0,l)\times[0,M-l)$.

Al borrar una letra de $R_i$, la composición usa entre las restantes un solo bloque para el resto de $R_i$, si no es vacío. Las otras letras van individuales en el orden físico indicado. Es la composición real, pues ninguna otra recta larga toca el centro. El bloque siempre es contiguo al llegar a su rayo. Conservamos también las composiciones de a lo sumo una parte, con escalera vacía.

Para ver el anidamiento, entre dos borrados del mismo rayo el bloque se acorta en el peso de la próxima letra borrada. Sus cortes se conservan o retroceden en ese peso, que es la ventana al invertir el recorrido. Cuando se termina un rayo, la fila de su último centro ya tiene individuales a todos los centros posteriores. En el siguiente borrado se suprime una de esas letras y se fusiona el resto de su rayo. La supresión tiene el mismo efecto en los cortes y la fusión solo elimina cortes. Las losas con sus espesores dan por tanto un ideal $G$ de serie $H_Q$ puro de grado $D-3$ por la [pila real](../../RESULTADO.md). Si la restricción no alcanza rango tres el ideal es vacío.

### Las dos pruebas por rayo

Tomamos
$$
 (r_1,q_1)=(a,D-d_1-a),\qquad
 (r_i,q_i)=(0,D-s_i)\quad(i\ge2). \tag{2}
$$
Son no negativos y no crecientes porque $a\le d_2$. En el orden físico de la fila de $R_i$, los futuros rayos suman $r_i$ a la izquierda y $q_i$ a la derecha del bloque del rayo actual.

En la primera fila de la banda $[s_{i-1},s_i)$, denotemos por $v$ la masa restante del rayo propio después de borrar su primera letra. La masa de la composición es $r_i+v+q_i$. Ningún corte está estrictamente entre $r_i$ y $r_i+v$. Por tanto $(r_i,s_{i-1},q_i)\notin G$, incluso si $v=0$. En la última sección de la banda se terminó el rayo y el corte $r_i$ entre los individuales da $(r_i-1,s_i-1,q_i-1)\in G$ cuando las dos partes son positivas. Se cumplen las dos pruebas. Esto da la inserción de $f$ para todo peso positivo.

## 2. Separación de los otros dos métodos

### Ningún eje sobre ese $G$

Supongamos (1) y sea $t$ la cantidad de rayos de masa $\Lambda$. Pongamos $\delta=D-\Lambda$. En $Q$ las únicas rectas de masa máxima son los $t$ rayos indicados. En efecto toda otra recta tiene dos letras y los dos pesos suman menos de $\Lambda$.

En el grado $\delta$ faltan en $G$ exactamente $t$ monomios del simplex. Justificamos el recuento. En la fórmula por soportes para $(1-T)^3H_Q(T)$ se parte de la contribución de todos los subconjuntos, que es $1$, y se restan los no generadores. Un soporte $S$ de la simplificación de masa $d(S)$ comienza en grado $D-d(S)$ con coeficiente uno, pues contribuye
$$
 T^{D-d(S)}\prod_{p\in S}(1-T^{w_p}).
$$
La mayor masa no generadora se alcanza exactamente en las rectas máximas completas. Por tanto el primer cambio con respecto a $1$ es $-tT^\delta$. Al dividir por $(1-T)^3$ se obtiene la afirmación. El mismo cálculo en rango dos para la contracción por $f$ da en grado $\delta$ el coeficiente $\delta+1-t$, ya que sus soportes no generadores de masa máxima son los rayos completos.

Los $t$ huecos de grado $\delta$ en $G$ ya se han exhibido en las pruebas de ausencia de (2), uno por cada rayo de masa máxima. Los puntos son distintos por sus coordenadas $s_{i-1}$. El primero tiene únicamente la coordenada $y$ nula, pues $0<a<d_2$. El segundo tiene $y=d_1>0$. En ninguna cara coordenada están ambos huecos. La proyección de un ideal sobre dos coordenadas coincide con la sección que deja la tercera en cero. En grado $\delta$ le faltan a lo sumo $t-1$ de sus $\delta+1$ monomios posibles. Supera así el coeficiente de la contracción y no puede caber en ninguna pared con esa serie.

### Ninguna pila real con $f$ al final

Sea $p'$ el centro penúltimo de una supuesta pila y $v=w_{p'}$. En la palabra final, cada bloque de masa $\Lambda$ que empieza en $b$ prohíbe un corte anterior en el intervalo abierto
$$
 (b,b+\Lambda-v).
$$
En efecto, la ventana de dicho corte quedaría estrictamente entre dos cortes finales. El intervalo está dentro de la longitud $D-v$ de la composición anterior. Para no tener cortes interiores debe quedar cubierto por un solo bloque de esa composición.

Cada uno de los dos bloques finales de masa $\Lambda$ necesita entonces en la palabra anterior un bloque de longitud al menos $\Lambda-v> \max_{p\in Q} w_p$. Allí todas las letras son individuales salvo el posible bloque del rayo de $p'$, de masa a lo sumo $\Lambda-v$. Un bloque de esta longitud no puede contener dos intervalos abiertos disjuntos de la misma longitud positiva. Así falla la última ventana, cualquiera que sea $p'$.

En particular bastan dos ternas disjuntas unitarias como $Q$, sin puntos extra. En esta elección de la pila de seis puntos los huecos son $(1,0,2),(0,3,0)$. En [Inserción por dos ejes, §4](INSERCION_DOS_EJES.md) se eligió otro ideal del mismo tamaño para mostrar que puede fallar el criterio. Con dos rayos de tamaño tres y más rayos individuales se obtienen ejemplos de todos los tamaños mayores.

## 3. Extensión con una restricción posterior arbitraria

Se mantiene la notación de §§1–2 y ahora permitimos rectas de cualquier longitud dentro de $T=R_3\cup\cdots\cup R_m$. Pedimos que toda recta de tres o más puntos que toque $R_1\cup R_2$ sea una de las dos rectas correspondientes por $f$. Ponemos $M=D-d_1-d_2$ y suponemos $T$ no vacío. Para la restricción a $T$ se usa un ideal puro $G_T$ con la serie requerida, o vacío en rango menor. Suponemos los dos datos siguientes.

- Para los rayos $R_3,\ldots,R_m$ tenemos los pares $r_i,q_i$ del criterio de inserción por dos ejes sobre $G_T$. Las alturas de las pruebas locales se cuentan desde cero a partir del rayo 3.
- Hay un orden $L$ de las letras individuales de $T$ cuya escalera contiene la proyección en $x,z$ de $G_T$. Entre sus cortes hay un $u$ con $r_3\le u\le M-q_3$.

**Proposición.** La inserción por dos ejes se aplica a $Q$ con los dos rayos iniciales. Si además se cumple (1) y todas las rectas de $Q$ distintas de los rayos de masa $\Lambda$ tienen masa estrictamente menor que $\Lambda$, valen las dos separaciones de §2.

En efecto, separamos $L=L_1L_2$ con masas $u,M-u$. El nuevo orden físico es
$$
 L_1,\ p,\ R_1,\ R_2\setminus\{p\},\ L_2 .
$$
Solo realizamos los borrados de los dos primeros rayos de §1. La última composición de estos es exactamente $L$. Por la hipótesis de proyección podemos colocar detrás la pieza de $T$ trasladada en $d_1+d_2$ por el eje $y$. La cuenta de la serie se mantiene por inserción real de los centros de los dos primeros rayos sobre $T$, sin exigir que $G_T$ sea una pila. Las ventanas y el grado de los maximales son los de §1.

Usamos
$$
 (r_1,q_1)=(u+a,M-u+d_2-a),\qquad
 (r_2,q_2)=(u,M-u).
$$
Estos pares preceden en el orden producto a $(r_3,q_3)$ y cumplen las dos pruebas por el mismo argumento de cortes de §1. Las demás pruebas son las de $G_T$ trasladadas. El primer hueco sigue teniendo solo $y$ nula, mientras que el segundo tiene $y>0$. La separación por grado subsiste. Para la última ventana, por el centro $p'$ pasa a lo sumo una recta de masa $\Lambda$, pues los rayos son disjuntos y no hay otras rectas de esa masa. Por tanto a lo sumo un bloque de la penúltima palabra tiene masa al menos $\Lambda-v$ y ninguno tiene masa mayor. Vale la misma contradicción.

La segunda hipótesis exige la cara en $x,z$. Una solución axial con $r_i=0$ para $i\ge3$ controla por sí sola la cara en $y,z$. Para recibir $T$ desde los dos rayos iniciales hay que justificar aparte la otra proyección. Las siguientes condiciones bastan.

- Si $G_T$ se construye por una pila real con traslados en $y$, su proyección en $x,z$ es la primera sección de esa pila. La escalera de esa sección se agranda al abrir los bloques en letras individuales y añadir el centro omitido al final. Esto da un orden $L$ de todos los individuales. Funciona también para una pila virtual con primera sección de ese tipo. Si $r_3=0$ tomamos $u=0$ y si $q_3=0$ tomamos $u=M$. Aun sin esas igualdades basta que $d_3$ sea al menos el mayor peso individual en $T$. En efecto $[r_3,M-q_3]$ tiene longitud $d_3$ y ningún salto entre cortes consecutivos de $L$ excede ese valor.
- Si todas las letras de $T$ tienen peso uno, toda proyección cabe por grado en la escalera de individuales y se dispone de todos los cortes enteros. Para peso común $a$ funciona igualmente si $G_T$ es la dilatación de un ideal unitario. En ese caso $\lfloor x/a\rfloor+\lfloor z/a\rfloor\le |T|-3$, la escalera de individuales es la dilatación de la unitaria y los cortes son todos los múltiplos de $a$. Al menos uno pertenece al intervalo requerido porque $d_3\ge a$.

Por ejemplo, para $T$ con peso común y rayos de uno o dos puntos se puede usar [D′ dilatado](../../continuacion-2026-11-27/informe.md). La solución axial en $y,z$ se deduce por el grado en unidades, pues antes de dilatar la escalera de los rayos tiene saltos de uno o dos. La proyección en $x,z$ se justifica por el segundo punto. Se admiten arbitrariamente muchas rectas internas de $T$ que no pasen por $f$.
