# Inserción por sectores con varios centros ausentes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué se construye

Sea $G$ un certificado puro de grado $d=D-3$ para el dual de una geometría ponderada de rango tres y masa $D$.
Los exponentes son enteros no negativos.
Escriba $\Delta_l$ para las ternas de suma $l$ y $F$ para el complemento de $G$ hasta el grado $d$.
Se va a insertar un punto nuevo de peso $w\ge1$.
Sean $r_1,\ldots,r_p$ las masas de sus rayos antes de la inserción.
Los rayos se forman agrupando los puntos anteriores por las rectas que pasan por el nuevo.
Así $p\ge2$ y $\sum_j r_j=D$.

Para cada $j$ con $r_j\ge2$ elija un centro $\alpha^j$ de grado $D-r_j$.
Si $r_j\ge3$ se exige $\alpha^j\in F$.
Para $r_j=2$ puede elegirse cualquier posición en $\Delta_{d+1}$.
No se eligen centros para los rayos unitarios.
Ponga $C$ igual a la unión de los conos de múltiplos de los centros y llame exteriores a los puntos fuera de $C$.
Exija para todo par de centros
$$
                    |\alpha^j\vee\alpha^k|\ge d+2,                      \tag{1}
$$
donde $\vee$ es el máximo coordenada a coordenada y las barras indican la suma de coordenadas.
Esto equivale a que los conos sean disjuntos hasta el grado $d+1$ inclusive.

Use sectores monótonos de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §2.
Es decir, en todo el ortante elija una etiqueta $s(v)\in\{1,2,3\}$ que se conserva al subir por su eje o bajar por cualquiera de los otros.
Defina
$$
     \psi(v)=v+e_{s(v)},\qquad Y=\mathbb N^3\setminus\psi(\mathbb N^3).
$$
La aplicación es inyectiva, pues la etiqueta de la imagen determina el eje utilizado.
Exija que todos los centros estén en $Y$.
Esto equivale a que $\psi$ conserve los exteriores.
En efecto, si $v$ exterior entra al cono de $\alpha$ por $i=s(v)$, entonces $v_i=\alpha_i-1$.
Al bajar las demás coordenadas se deduce $s(\alpha-e_i)=i$, lo que contradice $\alpha\in Y$.
Recíprocamente, cualquier preimagen de un centro es exterior por (1).

Prescriba el conjunto $J$ en **todos** los grados de cero a $d+1$ declarando ausentes exactamente
$$
                  C\ \cup\ \psi(F\setminus C).                         \tag{2}
$$
La unión se restringe a esos grados.
Todavía debe comprobarse si $J$ es un ideal de orden puro.
La prescripción separa el problema de mantener el perfil del problema de obtener el cierre por divisores.
En [Sectores radiales](SECTORES_RADIALES.md), con un centro y sectores concretos, se parte solo de los ausentes del grado superior y se demuestra una identidad en los demás grados.
Aquí se verifica directamente (2).
No se supone que los múltiplos exteriores de un monomio formen un conjunto conexo en el grado superior.

## 2. Criterio local

Use los tres requisitos siguientes.

**A.**
Para cada exterior $m\in F$ de grado menor que $d$, ponga $i=s(m)$.
Si $m+e_i+e_j$ es exterior, se exige $s(m+e_j)=i$.
Se comprueban los tres índices $j$.

**B.**
Cada $v\in F\cap J$ tiene un sucesor inmediato en $J$.

**B con etiqueta.**
Cada $v\in F\cap J$ tiene un sucesor inmediato en $J$ con etiqueta $s(v)$.

**Teorema candidato a mano.**

1. El conjunto prescrito $J$ es un ideal de orden puro de grado $d+1$ si y solo si cumple A y B.
   En ese caso certifica la inserción de peso uno.
2. Suponga A y B.
   Para cada $w\ge2$ considere los máximos
   $$
                \{t+(w-1)e_{s(t)}:t\in\max J\}.                        \tag{3}
   $$
   Para cualquier peso fijo $w\ge2$, dan el certificado buscado si y solo si se cumple B con etiqueta.

El teorema decide la construcción (1)–(3) con sus datos elegidos.
No afirma que todo certificado de una inserción tenga este origen.

## 3. Cierre y perfil

**Cierre.**
Un ausente central sigue siendo central al subir un paso.
Para un ausente exterior $\psi(m)$ de grado a lo sumo $d$ considere $z=\psi(m)+e_j$ exterior.
Ponga $i=s(m)$.
Si $s(m+e_j)=i$, entonces $z=\psi(m+e_j)$ y $m+e_j$ es un ausente exterior de $G$.
Así $z$ está ausente en (2).

Si falla la igualdad de etiquetas, $z$ no puede ser imagen.
En efecto, una preimagen por $i$ tendría que ser $m+e_j$.
Una preimagen por $j\ne i$ sería $\psi(m)$, de etiqueta $i$.
Por un tercer eje $k$, una preimagen de etiqueta $k$ obligaría a que $m-e_k$ tuviera etiqueta $k$ al bajar por $i,j$, y entonces también $m$.
Todas las posibilidades se contradicen.
Por tanto $z\in J$ y falla el cierre por divisores.
Esto prueba la equivalencia entre A y el cierre.

Para todo $m\in G$ se tiene $\psi(m)\in J$ porque $m$ es exterior y $\psi$ es inyectiva.
Bajo A se deduce $G\subseteq J$.
Los únicos elementos de $J$ de grado a lo sumo $d$ que aún necesitan un sucesor en $J$ son los de $F\cap J$.
Así B equivale a la pureza de grado $d+1$.

**Perfil.**
Por (2) hay una unión disjunta
$$
             J=\psi(G)\ \sqcup\ \bigl((Y\setminus C)\cap
                            \textstyle\bigcup_{l=0}^{d+1}\Delta_l\bigr).
$$
En efecto, cada punto de $J$ en la imagen tiene preimagen exterior, y precisamente las de $G$ se conservan.
Escriba $C_l=C\cap\Delta_l$ y $C_{-1}=\varnothing$.
Como $\psi$ conserva tanto el centro como el exterior, resulta
$$
       |Y\cap\Delta_l|=l+1,\qquad
       |Y\cap C_l|=|C_l|-|C_{l-1}|
                  =\sum_j(l+1-D+r_j)_+\quad (0\le l\le d+1).
$$
En la última igualdad se usó (1).
Los rayos unitarios aportan cero en estos grados.

La escalera de la contracción tiene serie $R$ con coeficientes
$$
         R_l=l+1-\sum_j(l+1-D+r_j)_+,qquad 0\le l\le D-2.
$$
En efecto, en cualquier orden de las partes, un rectángulo de anchos $(u,D-u)$ corresponde a cada prefijo propio de masa $u$.
Los ausentes mínimos son las parejas formadas por la masa anterior a cada parte y la masa posterior.
Sus grados son $D-r_j$, y dos de sus conos solo se cortan desde el grado $D$.
La escalera termina en $D-2$.
Luego $H_{J\cap Y}=R$ y $H_J=t H_G+R$.
Es precisamente la serie del peso uno por borrado y contracción.

## 4. Inflado

Sea $T=\max J$ y escriba $\langle T'\rangle$ para los divisores de las posiciones de $T'$.
La condición de inflado de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §2, es
$$
                       \psi(J)\subseteq\langle\psi(T)\rangle .         \tag{4}
$$
Bajo A y B equivale a B con etiqueta.

Para la suficiencia, cada $m\in G$ tiene $\psi(m)\in J\subseteq\langle\psi(T)\rangle$.
Para $m\in T$ la inclusión es inmediata.
Para $v\in F\cap J$ siga los sucesores en $J$ de la misma etiqueta.
Hasta alcanzar el último grado siguen ausentes en $G$.
Se llega a $t\in T$ con $t\ge v$ y $s(t)=s(v)$.
Así $\psi(t)\ge\psi(v)$.

Para la necesidad, tome $v\in F\cap J$.
Por (4) hay $t\in T$ con $\psi(t)\ge\psi(v)$.
Se tiene $t\ge v$.
De otro modo, en el eje $j=s(t)$ debería cumplirse $t_j=v_j-1$, con $t\ge v-e_j$.
Bajando por los otros ejes, $v-e_j$ tendría etiqueta $j$ y también $v$.
Esto contradice $\psi(t)_j\ge\psi(v)_j$.
Ponga $i=s(v)$.
Se tiene $t_i=v_i$ porque de otro modo $\psi(v)$ dividiría a $t\in J$, en contradicción con (2).
Por tanto $s(t)=i$.
Se puede bajar de $t$ hasta un sucesor inmediato de $v$ sin tocar la coordenada $i$.
Ese sucesor está en $J$ y conserva la etiqueta.

Si se cumple (4), el teorema 2.1 de la referencia da para (3)
$$
                t^{w-1}H_J+[w-1]R=t^w H_G+[w]R,
$$
donde $[a]=1+\cdots+t^{a-1}$ para $a\ge1$.
La última serie es la requerida por borrado y contracción al agregar copias paralelas.

Si falla (4), la serie es estrictamente menor en al menos un grado para cada $w\ge2$.
En efecto, llame $J_k$ al cierre de $\psi^k(T)$.
Los lemas B y C(i) del §2 de la referencia dan
$$
           J_{k+1}\ \subseteq\ \psi(J_k)\ \sqcup\ (J\cap Y).
$$
Para $k=0$ la inclusión es estricta si falla (4).
En cada paso el déficit anterior se traslada un grado hacia arriba y no puede compensarse.
Esto prueba la necesidad para todo $w\ge2$.

## 5. Realización de las etiquetas

**Sectores definidos por diferencias.**
Tome enteros $c_1,c_2,c_3$ y una prioridad fija y elija el máximo de $v_i-c_i$.
Una condición suficiente para $\alpha\in Y$ es que en $\alpha$ el máximo se alcance al menos dos veces.
En efecto, una preimagen elevaría un máximo a un máximo único.

Dos centros cualesquiera admiten simultáneamente esta condición suficiente.
Para $\alpha,\beta$ ordene los índices $i,j,k$ por diferencias $a_l=\alpha_l-\beta_l$ no decrecientes.
Ponga
$$
                 c_i=\beta_i+a_j,\qquad c_j=\alpha_j,\qquad c_k=\alpha_k.
$$
En el orden $i,j,k$, las diferencias de $\alpha$ respecto de $c$ son $(a_i-a_j,0,0)$ y las de $\beta$ son $(-a_j,-a_j,-a_k)$.
En ambos casos hay empate en el máximo.
Esto solo coloca los centros en $Y$.
Los requisitos del §2 siguen siendo necesarios para la construcción.

Para comprobar todas las etiquetas de esta forma hasta el grado $d+1$, reste el mínimo de los tres $c_i$ y trunque en $d+2$ todos los resultados mayores.
Los índices truncados no podían ganar en estos grados y siguen sin ganar.
Hay así $O(D^2)$ ternas que examinar porque al menos una entrada es cero.
Se usan las seis prioridades.
Para comprobar la pertenencia de los centros a $Y$ no hace falta exigir empates.
Basta comprobar $s(\alpha-e_i)\ne i$ para cada $i$ con $\alpha_i>0$.

**Sectores monótonos generales.**
Para una decisión finita use variables booleanas $L_{v,i}$ en el cubo $0\le v_j\le d+1$.
Indican la igualdad $s(v)=i$.
Exija exactamente una etiqueta por punto y las implicaciones de monotonía para cada paso del cubo que suba en el eje elegido o baje en los otros.
Toda solución se extiende al ortante truncando cada coordenada en $d+1$ antes de leer la etiqueta.
Un paso se proyecta a un paso del mismo tipo o no modifica la posición truncada.

Se pueden elegir también los centros mediante variables booleanas.
Para cada grado $D-r$ con $r\ge2$ presente entre los rayos, use como candidatos los ausentes de ese grado si $r\ge3$ y todas las posiciones del grado $d+1$ si $r=2$.
Seleccione exactamente tantos como rayos de masa $r$.
Excluya cada par que viole (1) e imponga la condición de pertenencia a $Y$ a cada seleccionado.

La pertenencia de $v$ a $C$ es la disyunción de las selecciones de candidatos que lo dividen.
Para (2), la pertenencia de $v$ a $\psi(F\setminus C)$ es la disyunción, sobre las coordenadas positivas $i$, de
$$
       (v-e_i\in F)\ \wedge\ (v-e_i\notin C)\ \wedge\ L_{v-e_i,i}.
$$
Con estos predicados se escriben directamente A y B o A y B con etiqueta.
Los conteos de selecciones se pueden expresar mediante sumas binarias.
El tamaño de la fórmula es polinómico en $D$.
No se afirma que sea polinómico el tiempo para decidir su satisfacibilidad.
No se enumeran órdenes de los rayos.

## 6. Control

El [programa](control_sectores_multiples.py) produjo el [registro](sectores_multiples.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_sectores_multiples.py
~~~

Para cada $d=1,2,3$ se probaron todas las parejas de posiciones de grados uno a $d+1$ en la construcción con máximos empatados.
Se tomó una prioridad fija para los sectores de diferencias del §5.
Se eliminó la repetición de etiquetas iguales en los grados de interés.
Se agregaron tres ensayos de sectores definidos por máximos de $(a v_1,b v_2-2,v_3^2-1)$ para $(a,b)=(1,2),(2,1),(2,3)$.
Se verificó la monotonía.

Para cada sector se eligieron todos los conjuntos de al menos dos centros en $Y$ que satisfacen (1) y cuyas masas de rayos suman a lo sumo $D$.
Para $d\le2$ se tomaron todos los conjuntos superiores previos exteriores no vacíos.
Para $d=3$ se usaron el conjunto completo y una muestra no vacía por elección de centros y sector.
Se verificó el perfil prescrito y se comprobó el cierre por divisores directamente.
Cuando se obtuvo un ideal puro se contrastó también la prueba de inflado con la condición (4) y con los perfiles para $w=2,3,4$.

Hubo 630, 28764 y 6376 ensayos respectivamente.
Son controles de las identidades de ideales y de la recurrencia de series.
No se presupone que cada conjunto superior elegido certifique una geometría.
Los controles no intervienen en la demostración.
