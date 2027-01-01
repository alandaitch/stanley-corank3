# Ternas de suma cero en el círculo y mosaicos de rombos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Consideremos una simplificación de rango tres con rectas largas de tres puntos.
Sus pesos son enteros positivos arbitrarios y corresponden a las multiplicidades del dual.

**Teorema candidato MHRX1.** Supongamos que podemos asignar a cada punto $p$
un elemento distinto $b_p$ de $\mathbb R/\mathbb Z$.
Exijamos únicamente
$$
                        b_p+b_q+b_r=0
                  \quad\text{para cada recta larga }pqr.             \tag{1}
$$
Entonces el vector $h$ de independencia del dual de la expansión es una O-sucesión pura.
No hace falta que toda terna de suma cero sea una recta.

**Corolario candidato MHRX2.**
En $\mathbb Z/m$, $m\ge4$, podemos tomar todas las ternas distintas de suma cero.
Tenemos entonces
$$
       H=\frac{m^2-3m+2\gcd(m,3)}6
        =\left\lfloor\frac{m(m-3)}6\right\rfloor+1
$$
rectas largas y solo $m-\gcd(m,3)$ parejas ordinarias.
Este número $H$ es máximo para los mosaicos unitarios del §2 con lado $m$.

La cantidad coincide con la del problema del huerto para grandes tamaños.
Véase [Green y Tao](https://arxiv.org/abs/1208.4714).
La prueba aquí es combinatoria y no usa la clasificación de configuraciones planas reales.

Para probar el teorema basta el caso de residuos módulo un entero $m$.
En efecto, escojamos representantes reales en $[0,1)$.
Cada suma de (1) vale un entero, que fijamos.
Este sistema lineal racional compatible tiene soluciones racionales arbitrariamente próximas.
Basta aproximar las variables libres tras la eliminación de Gauss.
Podemos conservar todas las diferencias no enteras entre puntos distintos.
Al tomar un denominador común obtenemos los residuos buscados.

Por tanto basta construir un certificado para cualquier subconjunto de los residuos
con cualquier selección de sus ternas de suma cero.
Usaremos un mosaico explícito y después permitiremos que desaparezcan puntos.

## 2. Un mosaico da un sistema de ternas

Escribamos $T_m=\{x\in\mathbb R_{\ge0}^3:\sum x_i=m\}$.
En esta nota los índices son $0,1,2$ y se leen módulo tres.
Tomamos mosaicos cara a cara en la red entera de ese triángulo.
Se admiten tres tipos de piezas con todos los lados unitarios en pasos de red.

* Triángulos de la orientación de $T_m$.
* Rombos formados por dos triángulos elementales.
* Hexágonos regulares formados por los seis triángulos elementales alrededor de un vértice.

Demos una etiqueta propia a cada triángulo del primer tipo.
Por cada lado suyo, sigamos el lado paralelo opuesto de la pieza vecina,
y así sucesivamente hasta el borde.
Cada arista recibe una sola etiqueta.
En efecto, para un lado de coordenada $i$ constante, el recorrido disminuye estrictamente $x_i$.
Parte de un lado inferior, de coordenada mínima en el triángulo.
Al pasar a la pieza siguiente entra por un lado superior.
Otra pieza triangular nunca puede recibirlo porque carece de lados superiores positivos.
Al invertir el recorrido, aumenta $x_i$ hasta llegar necesariamente a un triángulo.
No se sale por una arista exterior al aumentar $x_i$.
Así, en cada lado exterior aparece una vez cada etiqueta.
Hay exactamente $m$ etiquetas.

Demos pesos reales positivos $a_p$ a las etiquetas y pongamos $N=\sum a_p$.
Multipliquemos cada vector de arista por el peso de su etiqueta.
El contorno de cada pieza sigue cerrando.
Los recorridos entre dos vértices dan el mismo desplazamiento
porque cada ciclo es una suma de contornos con signos.
Fijando una esquina en la correspondiente de $T_N$ obtenemos posiciones para todos los vértices.
El borde recorre precisamente el de $T_N$.

Se conserva la partición cara a cara.
Es el argumento de [Tres órdenes acíclicos](TRES_ORDENES_Y_PSEUDOBOSQUES.md), §2,
incluyendo ahora los hexágonos.
Cada pieza sigue siendo convexa, con iguales ángulos y orientación.
Fuera de las aristas, la suma de los índices de los contornos da el índice del borde.
Se cancelan las aristas interiores.
Luego hay una sola cubierta dentro del triángulo y ninguna fuera.
La cobertura se extiende por cierre.
Las piezas incidentes a un vértice conservan todos sus sectores angulares y llenan su entorno relativo.
También se cubren ambos lados en cada arista interior.
Por tanto no hay identificaciones ni contactos nuevos.

Calculemos áreas en unidades del triángulo elemental.
Un rombo de pesos $a,b$ contribuye $2ab$.
Un hexágono de pesos $a,b,c$ contribuye $2(ab+bc+ca)$.
En efecto, es suma de tres segmentos, uno por dirección, y se parte en tres paralelogramos.
Los triángulos aportan $\sum a_p^2$.
Comparando con $N^2$ para todos los pesos, ninguna pieza no triangular repite etiqueta.
Cada pareja de etiquetas distintas aparece junta exactamente una vez.
Así los hexágonos dan ternas y los rombos dan parejas ordinarias.

Para pesos enteros se aplica [Polígonos truncados](POLIGONOS_TRUNCADOS.md), §§1–4.
Cada triángulo aporta $[a]$.
Cada rombo aporta $[a+b]-[a]-[b]$.
Cada hexágono aporta $[a+b+c]-[a]-[b]-[c]$.
El perfil es el requerido por la cuenta de parejas.
Se pueden deshacer hexágonos cualesquiera en sus tres rombos antes de asignar pesos.
Se conservan las etiquetas exteriores de cada hexágono.
Esto permite omitir ternas independientemente.

## 3. La construcción modular

Marquemos los puntos de la red de $T_m$ tales que $x_0-x_1\equiv0\pmod3$.
Cada triángulo elemental tiene exactamente un vértice marcado.
Agrupémoslos por ese vértice.

* Una marca interior da un hexágono regular.
* Una marca de esquina da un triángulo.
* Una marca en el interior de un lado da un trapecio con tres triángulos elementales.
  Elijamos uno de los dos extremos de su base mayor.
  Dejemos el triángulo de ese extremo y juntemos los otros dos en un rombo.

Así hay una etiqueta por cada marca del borde.
En el trapecio, los dos lados oblicuos llevan la etiqueta de ese triángulo.
Uno es lado suyo y el otro es opuesto a un lado suyo dentro del rombo.

Recorramos el borde desde $m e_0$ hacia $m e_1$, después hacia $m e_2$ y de vuelta.
Sea $S$ la distancia recorrida, módulo $3m$.
En cada paso $x_0-x_1$ aumenta en uno módulo tres.
Por tanto las marcas tienen $S\equiv-m\pmod3$.
Usemos la etiqueta
$$
                          b=(S+m)/3\pmod m .
$$
Es una biyección de las marcas exteriores con $\mathbb Z/m$.

Consideremos la marca interior $v$ y la dirección de lado de coordenada $i$ constante.
Pongamos $j=i+1$, $k=i+2$ módulo tres.
Al remontar la etiqueta por la cara superior se pasa a la marca
$$
                           v+2e_i-e_j-e_k .
$$
En efecto el lado compartido une los dos vecinos $v+e_i-e_j$ y $v+e_i-e_k$.
La marca indicada es el tercer vértice del triángulo elemental vecino.
Se continúa hasta que se anule $x_j$ o $x_k$.
La arista terminal pertenece al triángulo de esquina o es oblicua en el trapecio.
En efecto, si solo se anula la coordenada $j$, el paso anterior tenía $v_j=1$ y $v_k>1$.
Solo uno de los dos extremos de la arista tiene coordenada $j$ nula.
Lo mismo vale intercambiando $j,k$.
Por tanto lleva la etiqueta de la marca terminal.

La diferencia $v_j-v_k$ se conservó.
La distancia exterior de la marca terminal es
$S=i m+v_j-v_k$ módulo $3m$.
Son precisamente los dos lados que se encuentran en $m e_i$.
Así las tres etiquetas del hexágono son
$$
                  b_i=\frac{(i+1)m+v_j-v_k}{3}\pmod m .
$$
Su suma es $2m$ antes de reducir, luego cero en el grupo.

Sea $g=\gcd(m,3)$.
Tenemos $g$ esquinas marcadas y $m-g$ trapecios, luego $m-g$ rombos.
Por la cuenta de parejas quedan $(\binom m2-m+g)/3$ hexágonos.
Es el número exacto de ternas distintas de suma cero.
En efecto, el tercer residuo de una pareja está determinado.
Las parejas que repiten un punto son $\{b,-2b\}$ con $3b\ne0$.
Son $m-g$ parejas diferentes, pues una repetición con los papeles invertidos exigiría $4b=b$.
Resultan todas las ternas pedidas.
Podemos deshacer las que no queramos conservar.

## 4. La cota para los mosaicos

Sea $R$ el número de rombos en cualquier mosaico del §2.
En los $3(m-1)$ vértices del borde distintos de las esquinas hay dos segmentos exteriores incidentes.
Al menos una de las dos piezas correspondientes presenta allí un ángulo de sesenta grados.
Dos ángulos de ciento veinte excederían el ángulo llano.

Contemos esos extremos agudos de segmentos del borde, excluyendo las esquinas.
Un triángulo aporta a lo sumo dos.
Si tiene dos lados exteriores, comparten una esquina que no contamos.
Un rombo aporta a lo sumo uno.
Si tiene dos lados exteriores, su ángulo común está en una esquina
y los otros dos ángulos son obtusos.
Un hexágono no aporta ninguno.
Luego $3(m-1)\le2m+R$, es decir $R\ge m-3$.
Además $R\equiv\binom m2\pmod3$ por la cuenta de parejas.
Si tres no divide a $m$, la primera posibilidad es $m-1$.
Por tanto $R\ge m-g$ en todos los casos.
El §3 alcanza la cota y prueba MHRX2.
Esta cota no se aplica a todos los ideales puros.

## 5. Suprimir etiquetas

Después del §3 tenemos un mosaico fijo.
Sus posiciones de vértice son funciones lineales enteras de los pesos por el §2.
Denotemos por $V$ el conjunto de vértices, incluidos los del borde.
Para todo subconjunto no vacío $D\subseteq V$ escribamos
$d_i(D)=\min_{v\in D}v_i$ con las posiciones ya deformadas.
Para $0<t<1$ formemos la expresión
$$
  Q_a(t)=\sum_{\varnothing\ne D\subseteq V}
           (-1)^{|D|+1}\prod_{i=0}^2 (1-t^{d_i(D)}) .
$$
Para pesos enteros positivos, por inclusión y exclusión,
es el numerador de la serie del ideal de los sitios con denominador $(1-t)^3$.
Un vértice del borde aporta una caja vacía.
Por el §2, para la geometría del mosaico de rango tres se cumple
$$
 Q_a(t)=1-\sum_p t^{N-a_p}
 -\sum_L\left(t^{N-w_L}-\sum_{p\in L}t^{N-a_p}\right)-Tt^N ,
 \quad T=1-m+\sum_L(|L|-1).                                     \tag{2}
$$
Aquí $w_L$ es la suma de pesos sobre $L$, incluidas las rectas ordinarias en la suma exterior.

La misma igualdad vale para pesos racionales positivos.
Basta multiplicar por un denominador común $d$ y evaluar la identidad escalada en $t^{1/d}$.
Ambos miembros son continuos en los pesos no negativos.
Podemos entonces poner peso cero en todos los puntos que deseamos suprimir.
Las posiciones límite siguen siendo no negativas y son enteras para los pesos enteros restantes.

Otra forma de ver la especialización es mirar cada etiqueta por separado.
Sus coeficientes enteros en las tres coordenadas de un vértice son no negativos.
En efecto, podemos aumentar su peso sin cota manteniendo los demás fijos.
Esos tres coeficientes suman uno.
Así cada vértice asigna cada etiqueta a un solo eje.
Al suprimir etiquetas basta restringir la asignación a las que sobreviven.

En el miembro derecho, cada recta con al menos dos puntos positivos deja la recta restringida.
Las que conservan a lo sumo un punto positivo no dejan términos de grado menor que $N$.
Las etiquetas suprimidas solo afectan al término $t^N$.
Por tanto, hasta grado $N-3$ inclusive, obtenemos el numerador requerido para la restricción.
En el miembro izquierdo, la fórmula sigue contando la unión de cajas.
Admite cajas vacías y coincidencias entre vértices.
Todo sitio positivo conserva suma $N$ y produce un maximal de grado $N-3$.
Como la restricción pedida tiene rango tres, ambas series terminan en ese grado.
La igualdad hasta allí basta.

Si el denominador del §1 fuera menor que cuatro podemos multiplicarlo y escalar los residuos.
En la toma del mosaico completo mantenemos exactamente las ternas solicitadas
y podemos deshacer todas las demás antes de pasar al límite.
Esto completa MHRX1. $\square$

## 6. Ensayos auxiliares

El [programa](mosaicos_de_rombos.py) requiere Python 3.12, aserciones activas
y [el verificador de tres rayos](asignar_tres_rayos.py).
Reconstruye la red, propaga las etiquetas y compara con la fórmula del §3.
Integra los vectores de aristas y verifica el numerador de los divisores por alturas.
Reproducí el [registro](mosaicos_de_rombos.log) con

~~~sh
python3 -B mosaicos_de_rombos.py | diff - mosaicos_de_rombos.log
~~~

Se probaron cuatro regímenes por cada módulo entre cuatro y ochenta.
Se usaron pesos unitarios, pesos positivos variables, supresiones de puntos
y supresiones de puntos con selección de ternas.
Los 308 ensayos dieron 155 479 maximales.
Además quedaron solo tres puntos en cada posible posición hasta módulo diez.
Sin ternas elegidas, los 329 ensayos dieron un maximal cada uno.
La prueba a mano es independiente de los ensayos.

En la opción `--entrada`, la lista JSON `pesos` se indexa por residuos desde cero.
Un cero omite el residuo.
La lista opcional `ternas` indica las únicas ternas que se deben conservar.
Al omitirla se toman todas las ternas de suma cero entre los puntos presentes.
La salida usa índices consecutivos de los puntos presentes en `largas`.
La lista `residuos` convierte esos índices en residuos originales.
Los máximos se dan por sus exponentes efectivos.
La malla tiene tamaño cuadrático en el módulo y el barrido en la masa.

~~~sh
echo '{"pesos":[1,0,2,4,2,1,3],"ternas":[[0,2,5]]}' | python3 -B mosaicos_de_rombos.py --entrada
~~~
