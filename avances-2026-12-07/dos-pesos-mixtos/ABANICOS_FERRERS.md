# Abanicos, resolución plana y piezas de Ferrers en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos equivalencias

Sea $N$ una matroide sin lazos de rango tres sobre $n$ elementos.
Cada punto $p$ es una clase paralela de peso $a_p$.
Cada recta $L$ tiene masa $w_L=\sum_{p\in L}a_p$.
Sea $d_p$ la cantidad de rectas por $p$.
Tomemos el polinomio $H_N$ de los independientes del dual, en coordenadas $h$.

Un certificado es un ideal de orden puro con serie $H_N$.
Podemos usar tres variables, permitiendo variables ausentes.
En efecto, el primer coeficiente después del constante es a lo sumo tres.
El grado final es $n-3$.
Para grado cero alcanza el monomio uno.

**Teorema candidato a mano.**
Son equivalentes las siguientes condiciones.

1. Existe un certificado.
2. Existe una elección de sitios interiores cuyo abanico cumple (1).
3. Existe una partición monótona en piezas de Ferrers que cumple (5).

Las dos últimas condiciones permiten cambiar las incidencias originales.
Solo usan las masas de las rectas y los datos $(a_p,d_p)$.
El abanico permite aristas oblicuas.
Cada ideal puro en tres variables admite la resolución del §4.
No exigimos que los grados de las caras sean distintos.
La formulación por piezas incluye una diagonal obligatoria de marcas.
Esa diagonal no agrega maximales al certificado.

Las equivalencias no prueban la existencia para datos arbitrarios.
La construcción de los abanicos se inspira en los mosaicos con juntas.
La formulación por piezas parte de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).

## 2. Construcción del abanico

Use el triángulo $T_n$ de ternas reales no negativas $(x,y,z)$ de suma $n$.
Tome como sitios todos los puntos enteros de su borde.
Agregue cualquier conjunto $S$ de puntos enteros interiores.
Trabaje en las coordenadas $(y,z)$.
Procese los sitios por $s=y+z$ creciente, desempatando por $y$ creciente.

Empiece con el triángulo de vértices $(0,0),(0,1),(1,0)$.
La frontera móvil inicial es el segmento de $(0,1)$ a $(1,0)$.
Para cada $s=2,\dots,n$, proceda así.

1. Reemplace el extremo izquierdo $(0,s-1)$ por $(0,s)$.
   Agregue el triángulo formado por ambos extremos sucesivos y el vecino del antiguo.
2. Inserte los sitios $(y,z)$ con $y,z>0$ de esa suma, en el orden indicado.
   Cada vez, retire los vértices intermedios de la frontera dominados por el sitio nuevo.
   Dominación significa desigualdad débil en ambas coordenadas.
   Conserve los dos extremos axiales, incluso si alguno queda dominado.
   Los retirados son consecutivos.
   Incluya también sus dos vecinos inmediatos en la lista para el abanico.
   Si no hay retirados, use los dos vecinos entre los que entra el sitio.
   Una el sitio nuevo con cada vértice de la lista.
   Agregue un triángulo por pareja consecutiva de la lista.
   Sustituya la cadena anterior por los dos segmentos al sitio nuevo desde los vecinos conservados.
3. Reemplace el extremo derecho $(s-1,0)$ por $(s,0)$.
   Agregue el triángulo de los dos extremos sucesivos y el vecino del antiguo.

**Verificación geométrica.**
La frontera crece en $y$ y decrece en $z$ antes del paso 2.
Ambas variaciones son estrictas.
Considere los sitios procesados con $y,z>0$.
Sus máximos de Pareto forman los vértices intermedios de la frontera.
En efecto, un sitio previo nunca domina al nuevo por el orden de las sumas.
Los extremos axiales anteriores quedan dominados por sus reemplazos.
Solo puede aparecer una igualdad temporal en $y$ al insertar $(s-1,1)$.
Ese sitio comparte $y$ con el extremo derecho.
El paso 3 resuelve esa igualdad.

Considere el sitio nuevo $(y,z)$.
El vecino conservado izquierdo tiene primera coordenada menor que $y$ y segunda mayor que $z$.
Para el derecho se invierten las desigualdades.
Se admite igualdad de la primera coordenada en el extremo derecho mencionado.

Todo segmento reemplazado queda estrictamente a la vista del nuevo sitio.
En efecto, tiene pendiente negativa.
Si algún extremo está dominado, el sitio queda estrictamente por encima de su recta.
Esto usa una ecuación con ambos coeficientes positivos.
Sin extremos retirados, interpole sobre el segmento en la primera coordenada $y$.
El extremo derecho tiene suma menor que $s$ por el desempate.
La interpolación tiene suma menor que $s$, como se necesitaba.

Los triángulos del abanico tienen interiores disjuntos.
Cada segmento desde el sitio hasta el tramo permanece encima de la frontera.
Para verificarlo siga el segmento desde el punto del tramo hacia el sitio.
Cada segmento sucesivo de frontera tiene su recta por debajo del sitio.
Al cruzar su primera coordenada de comienzo, ya estamos por encima.
La desigualdad se mantiene por linealidad.
Esto también vale recorriendo la frontera en sentido contrario.
El abanico llena exactamente la región entre las dos fronteras.
Los pasos axiales agregan un triángulo exterior a la región previa.
En el paso 3, una frontera final vertical también da un triángulo no degenerado.

Al terminar, los sitios de $y+z=n$ dominan todos los anteriores.
La frontera final es ese lado completo, dividido en pasos unitarios.
Así obtenemos una triangulación del triángulo con exactamente los sitios elegidos.

## 3. Etiquetas y característica de Euler

Para una cara $F$, tome el mínimo coordenada a coordenada de sus vértices.
Denótelo por $b(F)$ y ponga $m(F)=n-|b(F)|$.
Una arista es interior si no está contenida en el borde exterior.
El perfil exigido, para cada $3\le j\le n$, es
$$
 \#\{Q\text{ triángulo}:m(Q)=j\}-
 \#\{E\text{ arista interior}:m(E)=j\}
 =
 \#\{L:w_L=j\}-\sum_{p:a_p=j}(d_p-1).                               \tag{1}
$$

Sea $\Gamma$ la unión de los divisores de $X^{v-(1,1,1)}$ para $v\in S$.
La unión puede ser vacía.
Fije $u\in\mathbb N^3$ y un conjunto $J$ de coordenadas.
Llamemos buenos a los vértices $v$ tales que $v_i>u_i$ para todo $i\in J$.
Considere las caras con todos sus vértices buenos.

**Hecho.**
El subcomplejo obtenido es conexo y tiene característica de Euler uno cuando no está vacío.

En efecto, la condición eventual sobre $x=n-s$ selecciona un prefijo del recorrido.
En ese prefijo solo debemos atender las condiciones sobre $y,z$.
La afirmación vale para el triángulo inicial y cualquier selección de sus vértices.
Cada nuevo sitio malo deja intacto el subcomplejo.
Al insertar uno bueno, sus vecinos buenos de la lista son consecutivos por monotonía.

Si ya había un sitio bueno, alguno de esos vecinos es bueno.
En efecto, algún vértice de la frontera domina al sitio previo en $(y,z)$.
Esto vale también para los sitios de los ejes.
Por tanto hay un vértice bueno en la frontera anterior.
Si queda a la izquierda de la lista, sirve el vecino izquierdo.
Su primera coordenada es mayor y su segunda supera la del sitio nuevo.
A la derecha se aplica el argumento simétrico.
En una actualización axial sirve el extremo antiguo, por maximizar la coordenada posiblemente restringida.
La otra coordenada no puede estar restringida, pues el nuevo sitio axial es bueno.

Tras el primer vértice bueno, cada agregado bueno forma un cono sobre un camino.
El camino puede ser un solo vértice.
Se mantienen la conexión y la característica uno.

**Cálculo relativo al borde.**
Para $J$ propio no vacío, el borde bueno es un camino o está vacío.
Con una condición sirve la esquina correspondiente cuando existe algún sitio bueno.
Con dos condiciones lleve la tercera coordenada a cero, sumándola a una de las otras.
Así habrá un buen sitio del borde si existe cualquier sitio bueno.
Con tres condiciones el borde no aporta nada.
Para $J$ vacío, disco y borde tienen características uno y cero.

La condición $b(F)\le u$ excluye que todos los vértices superen alguna misma cota.
Aplique inclusión y exclusión a esas tres cotas, restando las caras del borde.
Solo contribuyen $J$ vacío y $J$ completo.
Resulta
$$
 \sum_{\substack{F\text{ fuera del borde}\\ b(F)\le u}}
       (-1)^{\dim F}
 =1-\mathbf1_{X^u\in\Gamma}.                                         \tag{2}
$$
En efecto, existe un vértice bueno para las tres cotas exactamente cuando $X^u\in\Gamma$.

Sumando por grado, con $H_\Gamma$ la serie del ideal de orden, queda
$$
 (1-t)^3 H_\Gamma
 =1-\sum_Q t^{n-m(Q)}+\sum_{E\text{ interior}}t^{n-m(E)}-|S|t^n.       \tag{3}
$$
La fórmula vale también multigraduada, usando los exponentes $b(F)$.
El numerador matroidal hasta grado $n-3$ figura en [Diferencias](DIFERENCIAS.md), §2.
Comparándolo con (3), obtenemos la equivalencia entre (1) y $H_\Gamma=H_N$.
Todo certificado inicial se recupera eligiendo sus exponentes maximales más $(1,1,1)$ como sitios.
Esto prueba la primera equivalencia.

## 4. Resolución monomial

Trabaje sobre cualquier cuerpo en el anillo de polinomios $A$ de tres variables.
Sea $I$ el ideal de los monomios que no pertenecen a $\Gamma$.
Considere los módulos libres
$$
 F_3=\bigoplus_{v\in S}A(-v),\quad
 F_2=\bigoplus_{E\text{ interior}}A(-b(E)),\quad
 F_1=\bigoplus_Q A(-b(Q)),\quad F_0=A .
$$
Oriente los triángulos coherentemente y elija una orientación para cada arista.
De cada cara $F$ pase a sus cocaras inmediatas $G$.
Use la incidencia con signo, multiplicada por $X^{b(F)-b(G)}$.
El exponente es no negativo por la inclusión de caras.
Envíe cada triángulo $Q$ a $X^{b(Q)}$ en $F_0$.
Las incidencias opuestas se cancelan, dando un complejo.

**Exactitud.**
En multigrado $u$, retenga solo las caras de (2).
Equivale a tomar cocadenas relativas al borde unido con los tres subcomplejos de una condición.
Llame $Y$ a esa unión.
Es conexa, pues cada subcomplejo no vacío es conexo y toca el borde.
Las matrices en ese multigrado son las incidencias escalares.
Extienda los valores por cero sobre $Y$.

Una función en los vértices con diferencia nula en todas las aristas es constante.
Como vale cero sobre el borde, se anula.
Esto da inyectividad en $F_3$.

Una función orientada sobre las aristas con suma nula en cada triángulo es una diferencia.
Para verlo, integre desde un vértice del borde a lo largo de caminos.
Las sumas en ciclos simples son cero, sumando los triángulos encerrados.
Así la integral no depende del camino.
La función obtenida se anula sobre $Y$ por conexión.
Esto da exactitud en $F_2$.

Por (2), el cociente en $F_1$ por la imagen anterior tiene dimensión $1-\mathbf1_{X^u\in\Gamma}$.
Si hay algún triángulo retenido, la aplicación hacia $F_0$ es sobreyectiva en ese multigrado.
Si no lo hay, el cociente tiene dimensión cero.
La aplicación inducida es entonces inyectiva y su imagen coincide con $I_u$.
Resulta una resolución libre de $A/I$.
Se permiten incidencias con etiquetas iguales y, por tanto, cancelaciones.
No se afirma minimalidad ni se requiere una hipótesis de genericidad.

## 5. Partición de la escalera completa

Use la escalera
$$
 E_n=\{u=(i,j)\in\mathbb N^2:i+j\le n-2\}.
$$
Una pieza tiene esquina noreste $m\in E_n$.
Tome un ideal de orden finito no vacío en dos variables.
Las celdas de la pieza son $m-v$ para cada exponente $v$ del ideal.
Todas deben quedar en $E_n$.
La serie de la pieza suma $t^{|v|}$ para esos desplazamientos $v$.
Llamaremos $A(t)$ a la suma de las series de todas las piezas.

Exigimos que las piezas particionen $E_n$.
En cada celda $u$, escriba $\sigma(u)=|m|$ para la esquina de su pieza.
La **monotonía** pide
$$
 \sigma(u)\le\sigma(u+e_i)
$$
cada vez que ambas celdas estén en la escalera.
Se admite igualdad.

**Piezas a partir de los sitios.**
Marque $(y-1,z-1)$ por cada sitio con $y,z>0$.
Esto incluye toda la diagonal $i+j=n-2$ y las marcas procedentes de $S$.
Para cada celda $u$, tome la primera marca $m\ge u$ en el orden del barrido.
Siempre existe por la diagonal.
La marca elegida para $u$ tiene suma mínima entre las que dominan a $u$.
Por eso se cumple la monotonía.

Las celdas asignadas a cada marca forman una pieza.
Si $u\le v\le m$, toda marca anterior que domine a $v$ también domina a $u$.
Así cada marca recibe los puntos de su rectángulo no cubiertos anteriormente.
Los desplazamientos hacia el suroeste desde $m$ constituyen un diagrama de Ferrers.

**Sitios a partir de las piezas.**
Marque todas las esquinas.
La diagonal está necesariamente marcada porque sus celdas son maximales en $E_n$.
Para cada marca $m$ fuera de esa diagonal, tome el sitio
$$
 (n-2-|m|,\ m_1+1,\ m_2+1).
$$
Si otra marca $m'$ domina a $u$, siga un camino creciente de $u$ a $m'$.
La monotonía da $\sigma(u)\le\sigma(m')=|m'|$.
Como la esquina propia también domina a $u$, resulta
$$
 \sigma(u)-|u|=\min_{m'\ge u}(|m'|-|u|).
$$
El mínimo recorre las marcas dominantes.
La vuelta por el barrido puede cambiar la pieza de alguna celda por desempate.
Conserva las marcas y la serie $A(t)$.

**Serie de las columnas.**
Recupere $\Gamma$ desde esos sitios.
Sobre la celda $u$, la cantidad de monomios en la primera coordenada es $n-2-\sigma(u)$.
En efecto, el sitio dominante con mayor primera coordenada corresponde a la menor suma transversal.
Si solo dominan marcas de la diagonal, la cantidad es cero.
Esto explica por qué la diagonal no agrega generadores.

Sea $R_n(t)=\sum_{j=0}^{n-2}(j+1)t^j$.
Sumando las columnas se obtiene
$$
 (1-t)H_\Gamma(t)=R_n(t)-t^{n-2} A(1/t).
$$
Equivalentemente,
$$
 A(t)=t^{n-2}R_n(1/t)+(1-t)t^{n-3}H_\Gamma(1/t).                     \tag{4}
$$

**Perfil positivo.**
Para una lista de pesos $a_1,\dots,a_l$ de suma $w$, con $l\ge2$, defina
$$
 B(a_1,\dots,a_l)=\frac{l-1-\sum_i t^{a_i}+t^w}{(1-t)^2}.
$$
Es el polinomio invertido del dual de la matroide de rango dos con esas clases.
Esto se deduce del numerador de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).
Escriba $B_L$ para la lista de pesos de la recta $L$.
Ponga $C_a=B(1,\dots,1)$ con $a$ unos para $a\ge2$, y $C_1=0$.
La condición sobre las piezas es
$$
 \boxed{A(t)=\sum_L B_L(t)+\sum_p C_{a_p}(t).}                         \tag{5}
$$

Para demostrarla, use el numerador matroidal completo
$$
 (1-t)^3H_N(t)=
 1-\sum_L t^{n-w_L}+\sum_p(d_p-1)t^{n-a_p}-h_{n-3}t^n .
$$
En efecto, el conteo por conjuntos generadores de Diferencias omite únicamente el vacío.
Ese término tiene grado $n$.
El coeficiente se identifica por el grado superior de $H_N$.
Evaluando en uno resulta
$$
 h_{n-3}=\sum_L(|L|-1)-s+1,
$$
donde $s$ es la cantidad de puntos y $|L|$ cuenta puntos.

Para calcular el objetivo, use $H_N$ en lugar de $H_\Gamma$ en (4).
El primer término da $C_n$.
Al multiplicar por $(1-t)^2$, el resultado es
$$
 n-1+h_{n-3}-nt+\sum_L t^{w_L}-\sum_p(d_p-1)t^{a_p}.
$$
Esta expresión también resulta de multiplicar el lado derecho de (5) por $(1-t)^2$.
En efecto, los términos de punto aparecen $d_p$ veces con signo negativo.
La corrección $C_{a_p}$ devuelve una copia y resta $a_p t$.
La identidad incluye $a_p=1$ porque su corrección es cero.
Así (4) implica la equivalencia entre (5) y $H_\Gamma=H_N$.
Esto completa la prueba del teorema. $\square$

## 6. Una condición suficiente con rectángulos

Escriba $[a]=1+t+\cdots+t^{a-1}$.
Cada pieza rectangular de lados $a,b$ aporta $[a][b]$.
El perfil (5) siempre se descompone algebraicamente en aportes de este tipo.

Tome un árbol binario de sumas por cada recta.
Sus hojas iniciales tienen los pesos de los puntos de la recta.
Cada nodo interno suma las etiquetas de sus dos hijos.
Si los hijos tienen etiquetas $a,b$, pida un rectángulo de lados $a,b$.
La suma de sus series para el árbol es $B_L$.
En efecto,
$$
 (1-t)^2[a][b]=1-t^a-t^b+t^{a+b}.
$$
Al sumar sobre el árbol se cancelan todas las etiquetas internas salvo la raíz.
Por cada punto, elija una sola aparición de su hoja.
Reemplácela por un árbol de hojas unitarias.
Así se agregan las correcciones $C_{a_p}$ de (5).

Más generalmente, tome cualquier bosque binario de sumas con las siguientes etiquetas.

- Las raíces tienen las masas $w_L$, con multiplicidad.
- Las hojas son $n$ unos y $d_p-1$ copias de cada $a_p$.

Se admite un árbol de un solo vértice.
El mismo telescopaje da (5), sin preservar la incidencia punto por punto.
Por tanto basta una partición monótona de $E_n$ en los rectángulos correspondientes.
La descomposición algebraica garantiza el área, pero no la colocación de los rectángulos.
Este último paso queda abierto.

## 7. Controles finitos

Vea el [programa](control_abanicos_ferrers.py) y el [registro](abanicos_ferrers.log).
Use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B control_abanicos_ferrers.py
~~~

Para $3\le n\le7$, recorrimos todos los subconjuntos de sitios interiores, incluido el vacío.
Controlamos 33866 conjuntos con 1142072 triángulos en total.
Verificamos las orientaciones, las áreas y las multiplicidades de las aristas.
Comparamos el numerador multigraduado de (3) con la enumeración directa de divisores.
Comprobamos las piezas, la monotonía y la identidad (4).

También recorrimos todas las simplificaciones etiquetadas de rango tres en ese intervalo.
Para generarlas elegimos rectas de tres o más puntos sin repetir pares.
Excluimos la recta completa y completamos los pares restantes.
Para cada simplificación probamos cada lista positiva de pesos con la masa total indicada.

En los 11714 casos ponderados, calculamos $H_N$ sumando por subconjuntos generadores.
Construimos el perfil de (5) con los árboles del §6.
Cada perfil apareció entre los obtenidos por sitios, siempre con la serie correspondiente.
No verificamos que los rectángulos del bosque puedan colocarse sin modificar sus piezas.
Los controles no se usan en las pruebas.
