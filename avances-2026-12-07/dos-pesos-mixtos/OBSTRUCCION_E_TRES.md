# Inserción tropical sin crecimiento en el grado anterior

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué se decide

Use los [pasos de pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1.
Sea $N$ una geometría de rango tres con pesos enteros positivos $a_p$ y masa $n$.
Escriba $H$ para la serie del dual de su expansión.
Agregue un punto nuevo $f$ de peso uno, sin crear paralelos.
Llame $H'$ a la serie resultante.
Escriba $d=n-3$ y denote por $h_j,h'_j$ los respectivos coeficientes.
Fije un certificado anterior con conjunto de maximales $T$ en grado $d$.
Use exponentes y ponga
$$
 \Delta_l=\{t\in\mathbb N^3:|t|=l\},\qquad
 C_i(t)=\{u\in\Delta_d:u_j\le t_j\text{ para todo }j\ne i\}.
$$
Denote por $e_i$ los vectores unitarios.
Llame $B$ al conjunto de $v\in\Delta_{d+1}$ con todos sus predecesores inmediatos en $T$.

**Teorema candidato a mano.**
Siempre $h'_d\ge h_d$.
Hay igualdad exactamente con pesos unitarios y prolongación de todas las rectas largas previas.
Llamamos larga a una recta con al menos tres puntos.
En ese caso las rectas largas previas son disjuntas.

Bajo la igualdad, existe un paso tropical para $T$ exactamente cuando se cumplen dos condiciones.

1. Para cada $t\in T$ existe algún $i$ con $C_i(t)\subseteq T$.
2. Se tiene $|B|\ge h'_{d+1}$.

La primera condición se prueba por separado para cada cara.
No hace falta buscar firmas simultáneas.
Además, bajo la igualdad, siempre existe **algún** certificado anterior compatible.
Pero hay certificados alcanzables incompatibles.
Los ejemplos del §6 refutan las afirmaciones por estados $E(2)$ y $E(3)$ de [Extensión](../../avances-2026-11-29/extension/RESULTADO.md), §1.
No descartan trayectorias diferentes para un mismo orden de puntos.

## 2. La igualdad numérica

Los rayos de $f$ sobre los puntos previos son rectas enteras o puntos aislados.
Son una partición.
Llame $g_1,\ldots,g_m$ a sus masas.
Ponga $\delta_p=1$ para un rayo individual $p$ y cero para los demás puntos.
Sea $d_p$ la cantidad de rectas previas por $p$.
Escriba $w(L)$ para la masa de una recta previa $L$ y $x_+=\max(x,0)$.

Por [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §1, y la [fórmula de rango dos](../../avances-2026-11-29/extension/RESULTADO.md), §3,
$$
\begin{aligned}
 h_d-h_{d-1}
 &=d+1-\sum_L(w(L)-2)+\sum_p(d_p-1)(a_p-2)_+,\\
 h'_d-h_{d-1}
 &=d+1-\sum_i(g_i-2)_+.
\end{aligned}
$$
Use $h_{-1}=0$.
Al restar se cancelan las rectas prolongadas.
Cada punto aparece en $d_p-1+\delta_p$ rectas no prolongadas.
Expanda $w(L)=|L|+\sum_{p\in L}(a_p-1)$.
Como $(a_p-1)-(a_p-2)_+$ indica $a_p\ge2$, queda
$$
 h'_d-h_d=\sum_{L\ \mathrm{no\ prolongada}}(|L|-2)
                  +\sum_{p:a_p\ge2}(d_p-1+\delta_p).                    \tag{1}
$$
El rango tres da $d_p\ge2$ para todo $p$.
Esto prueba la afirmación de igualdad.

Suponga en adelante que hay igualdad.
Hasta grado $d$ solo las rectas largas quitan puntos del simplex completo.
Cada recta prolongada gana una unidad de masa al subir la masa total en uno.
Su término prohibido conserva el grado.
Las demás rectas antiguas son ordinarias.
Las nuevas que no prolongan ninguna anterior también son ordinarias.
Por tanto $h'_j=h_j$ para todo $0\le j\le d$.

## 3. De condiciones individuales a una firma

Llamemos admisible para $t$ al color $i$ si $C_i(t)\subseteq T$.
La condición 1 del §1 permite repartir $T$ en tres colores con esta propiedad.
Toda cara de color $i$ lleva su cono completo $C_i(t)$ del mismo color.
Damos la construcción.

Si $i\ne j$ y $C_i(t),C_j(u)$ se cortan, uno contiene al centro del otro.
En efecto, la intersección exige $t_i\le u_i$ y $u_j\le t_j$.
Según la comparación en la tercera coordenada, $t\in C_j(u)$ o $u\in C_i(t)$.

Use los colores $x,y,z$.
Sea $Z$ la unión de $C_z(u)$ sobre todos los $u\in T$ sin colores admisibles $x,y$.
Estos conos están incluidos en $T$.
Pinte $Z$ de color $z$.
Un cono admisible $C_i(t)$ con $t\notin Z$ e $i\in\{x,y\}$ evita $Z$.
Si cortase alguno de los conos usados, contendría a su centro $u$.
Pero entonces $C_i(u)\subseteq C_i(t)$, contradicción.

Así cada punto restante admite al menos uno de los colores $x,y$ en $T\setminus Z$.
Dentro de la fila de cota $z=k$, ordene las posiciones por $x$ creciente.
Los puntos que admiten $x$ forman un intervalo final.
Los que admiten $y$ forman un intervalo inicial.
En efecto, moverse hacia el extremo correspondiente achica el cono admisible.
Estos intervalos cubren la fila restante, posiblemente con intersección.
Al bajar $k$ en una unidad, ninguna de las dos capacidades disminuye.
Para $x$, traslade los puntos subiendo $x$ y bajando $z$.
Cada nuevo cono está contenido en el antiguo, y análogamente para $y$.

Recorra las filas desde $k=d$ hasta cero.
Pinte un intervalo final con $x$ y uno inicial con $y$, sin solapamiento.
En cada lado conserve como mínimo la longitud elegida en la fila precedente.
Al empezar, esos mínimos valen cero.
Si hay huecos en la fila restante, los intervalos admisibles son disjuntos.
Tome ambos completos.
Si la fila restante está completa, sus capacidades suman al menos su longitud.
Los mínimos caben individualmente y su suma no supera la longitud de la fila precedente.
Por tanto se puede repartir la longitud entre esos límites.

La coloración obtenida conserva todos los conos.
El intervalo final conserva el color al pasar una unidad de $y$ a $x$.
Su longitud no decreciente garantiza lo mismo al pasar una unidad de $z$ a $x$.
Estos pasos generan todo $C_x(t)$.
Para $y$ vale el argumento simétrico y para $z$ se usaron conos completos.

## 4. Equivalencia con el paso tropical

Una firma asigna un color $i$ a cada $t\in T$.
Su monotonía exige ese mismo color en $C_i(t)\cap T$.
La imagen de $t$ es $t+e_i$.
Las imágenes son distintas por monotonía.
En efecto, $t+e_i=u+e_j$ con $i\ne j$ daría $u\in C_i(t)$.

Un paso conserva todos los puntos de $T$ como divisores de imágenes.
Por la igualdad numérica, esos son todos los divisores en grado $d$.
Cada maximal nuevo, sea imagen o no, debe pertenecer a $B$.
Esto prueba la condición de cantidad.
Si $t$ tiene color $i$, entonces $t+e_i-e_j\in T$ para todo $j\ne i$ con $t_j>0$.
La monotonía impone color $i$ en cada uno de esos puntos.
Repitiendo se obtiene $C_i(t)\subseteq T$, como se pedía.

Recíprocamente tome la firma del §3.
Todas sus imágenes pertenecen a $B$.
Agregue elementos distintos de $B$ fuera de las imágenes hasta tener $h'_{d+1}$ maximales.
Esto es posible por la segunda condición y porque $h'_{d+1}=|T|+m-1$.
La última identidad sigue de la inserción y de los $m-1$ máximos de rango dos.

Cada agregado $v$ verifica automáticamente la regla de la recta tropical.
En caso contrario existiría $t$ de color $i$ con
$$
 v_i-1\ge t_i,\qquad v_j\le t_j\quad(j\ne i).
$$
Pero $v-e_i$ pertenecería a $C_i(t)$ y tendría color $i$.
Así $v$ sería una imagen, contradicción.
Los divisores en grado $d$ son exactamente $T$, por construcción.
Se conservan las capas inferiores y se obtiene el certificado por el §2.

### Lectura por la característica de Euler

Tome $F=\Delta_d\setminus T$.
En la malla triangular cuente sus puntos, aristas unitarias y triángulos elementales completos.
Escriba sus cuentas como $V,E,U+D$, respectivamente.
En $U$ cuente los triángulos dados por las tres extensiones de un mismo punto.
En $D$ cuente los dados por los tres predecesores de un mismo punto.
Ponga $\chi=V-E+U+D$.

La cantidad de posiciones prohibidas en grado $d+1$ es $3V-E+D$.
Cada punto de $F$ prohíbe sus tres extensiones.
Dos tienen una extensión común exactamente cuando son vecinos.
Tres la tienen exactamente en los triángulos de $D$.
Ningún punto tiene cuatro predecesores inmediatos.

Los puntos ausentes en grado $d-1$ corresponden a los triángulos de $U$, por pureza.
Con el convenio $\binom{a}{2}=0$ para $a<2$, la fórmula de rectas da
$$
 V=\sum_i\binom{g_i-1}{2},\qquad
 U=\sum_i\binom{g_i-2}{2},\qquad
 |\Delta_{d+1}|-h'_{d+1}=\sum_i\binom{g_i}{2}.
$$
Si $d=0$ se toma $U=0$.
Restando $2V-U$ en la comparación de ausencias resulta
$$
                 |B|\ge h'_{d+1}\quad\Longleftrightarrow\quad
                 \chi\le\#\{i:g_i\ge2\}.
$$

## 5. Elección libre del certificado anterior

En los casos de igualdad, ordene arbitrariamente las masas de los rayos de $f$.
Sea $E$ su escalera en $xy$ con cortes internos $s_i=\sum_{k\le i}g_k$.
Use esquinas $(s_i-1,n-s_i-1)$ y ponga $s_0=0$.
Tome como ideal anterior
$$
                \{(x,y,z):x+y+z\le d,\ (x,y)\in E\}.
$$
Es puro de grado $d$ porque siempre se puede subir $z$ hasta ese grado.
Los generadores prohibidos en el plano tienen exponentes $(s_{i-1},n-s_i)$.
Sus grados son $n-g_i$.
Dos distintos tienen mínimo común múltiplo de grado al menos $n$.
Así en grados hasta $d$ quitan exactamente los términos de las rectas largas del §2.
Se obtiene la serie anterior.
La proyección ya cabe en $E$.
Subir por $z$ y agregar la escalera en la base da la inserción usual.
La firma constante $z$ cumple la monotonía.
Las caras agregadas tienen $z=0$ y cumplen la regla de la recta.
Esto trata la elección del certificado anterior, sin imponer un recorrido hasta él.

## 6. Dos estados alcanzables que no admiten el paso

Los ejemplos usan pesos uno.
En cada etapa las únicas rectas largas son las indicadas por las familias de puntos.
Se agregan rectas ordinarias para las parejas restantes.
Escribimos $abc$ para el exponente $(a,b,c)$.
En cada paso previo elija la firma constante indicada.
Tome como caras nuevas todos los puntos del grado superior previsto que no sean imágenes.

**Tres ternas.**
Use las ternas $123,456,789$ y el orden $1,2,4,5,3,6,7,8,9$.
Con tres o cuatro puntos iniciales tome toda la capa superior.
Elimine $200$ en grado dos y $300,030$ en grado tres.
En grados cuatro y cinco elimine las dos potencias puras correspondientes a $x,y$.
En grado seis elimine las tres potencias puras.
Las capas inferiores son siempre completas.
Las ausencias cuentan una por cada terna completa, como exige la fórmula de las rectas.
De grado cero a uno y de uno a dos use la firma $y$.
En los demás pasos use $x$.

Al agregar un punto sobre las tres ternas vale la igualdad del §2.
Ningún $t$ admite color.
Para cada color, su cono contiene la potencia pura correspondiente.

**Dos rectas de cuatro puntos.**
Este ejemplo fue encontrado por el agente de álgebra de Codex.
Use dos familias disjuntas de cuatro puntos.
Empiece con dos puntos de la primera y uno de la segunda.
Los tamaños sucesivos serán $(2,1),(2,2),(3,2),(3,3),(4,3),(4,4)$.
Cada familia constituye una recta cuando tiene al menos dos puntos.
Use siempre la firma $y$.
En grados cero y uno tome la capa completa.
En los demás grados las ausencias superiores son las siguientes.

| Grado | Ausencias |
|---|---|
| 2 | $002$ |
| 3 | $102,003$ |
| 4 | $202,112,103,004$ |
| 5 | $302,212,203,122,113,005$ |

En grado máximo cuatro queda ausente también $102$ en la capa inmediatamente inferior.
En grado máximo cinco quedan ausentes $202,112$ en la inmediatamente inferior.
Se comprueba buscando las ternas de extensiones ausentes.
Las demás capas inferiores están completas.
Las cuentas corresponden a las longitudes $4,3$ y luego $4,4$.
Agregue un punto en las dos rectas.
Para la cara $104$ cada color fuerza una ausencia entre $203,113,005$.
Ninguna elección es posible.

**Verificación de los recorridos.**
Todo hueco con predecesor por el eje usado proviene de un hueco anterior.
Por tanto todas las imágenes previstas están presentes.
Hay que verificar también la regla de la recta para cada agregado.
Para verificarla no basta en general comprobar que no sea imagen.
En estos ejemplos los únicos agregados con coordenada positiva en ese eje son
$$
                       (1,h-1,0)\quad\text{o}\quad(0,1,h-1),
$$
según el ejemplo, al llegar al grado $h$.
Su coordenada en el eje usado vale uno.
Su único posible testigo de infracción es el predecesor inmediato por ese eje.
Este predecesor era un hueco, como exigimos.
Los demás agregados tienen cero en dicho eje y la regla es automática.
Los estados finales son por tanto alcanzables en el sentido débil.
No se requiere una partición monótona del espacio completo.

## 7. Control

El [programa](control_obstruccion_e_tres.py) produce el [registro](obstruccion_e_tres.log).
Usé Python 3.12 con aserciones.
Los controles no intervienen en las demostraciones.

Probé todos los subconjuntos de las capas de grado hasta cuatro, incluido el vacío.
Comprobé el recuento triangular de las ausencias superiores e inferiores.
Cuando cada cara admite algún cono construí la firma simultánea.
Verifiqué conos, imágenes y la regla de la recta para todos los agregados posibles.

| Grado | Conjuntos | Con firma de conos completos |
|---|---:|---:|
| 0 | 2 | 2 |
| 1 | 8 | 8 |
| 2 | 64 | 48 |
| 3 | 1024 | 336 |
| 4 | 32768 | 2497 |

Para los dos ejemplos calculé los vectores por conjuntos generadores.
Comparé cada capa y comprobé todas las imágenes y la regla para las caras agregadas.
Al intentar prolongar las tres ternas quedan 27 posiciones admisibles en el grado siguiente.
Se requieren exactamente 27, pero las 25 caras previas carecen de color.
Para las dos rectas de cuatro quedan 16 posiciones admisibles y se requieren 16.
Una sola cara previa carece de color.
En ambos casos el obstáculo afecta a la firma monótona.
