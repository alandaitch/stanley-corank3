# Estabilización en direcciones contenidas en una recta o en una base

Fijemos un espacio lineal $S$ de rango tres y sus clases paralelas.
Tomemos vectores enteros no negativos $a=(a_p)$ y $b=(b_p)$.
La clase $p$ tendrá peso $ta_p+b_p$, para $t=1,2,\ldots$.
Suponemos $a_p+b_p>0$ en cada clase, y $s=\sum a_p>0$.
Sea $W=\sum b_p$ y sea $T=1-|S|+\sum_L(|L|-1)$.
Aquí $|S|$ cuenta los puntos simplificados.

**Teorema.** Supongamos que el soporte de $a$ está contenido en una recta o una base.
Sea $n=3T+1$, sea $M=nW3^{n-1}$ y sea $A=M+1$.
Para todos los enteros $t\ge A$, la existencia de certificado puro es equivalente.
Por tanto, comprobar los enteros $1,\ldots,A$ decide esta familia entera.
La cota es independiente de las proporciones $a_p$.
La afirmación no presupone que el certificado en el ancla exista.

## El primer orden de una familia de cajas

Utilizamos las firmas cerradas de SEMILINEAL.md.
Una firma es un poliedro racional en $(t,X)$, con $3T$ anchuras $X_{ij}$.
Impone no negatividad, las sumas por caja, órdenes y emparejamientos de exponentes.
La especialización fijada en el teorema convierte las restricciones en afines.
Con $t>0$, coincidir los numeradores garantiza $T$ cajas distintas no vacías.

Sea $(t_0,X^0)$ una solución entera con $t_0>0$.
Consideremos cualquier dirección racional del cono de recesión de esa firma.
La coordenada temporal es estrictamente positiva en toda dirección no nula.
En efecto, las anchuras de cada caja son no negativas y suman $st+W$.
Normalizando esa coordenada a uno obtenemos pendientes $q_{ij}\ge0$, de suma $s$.
A lo largo de la semirrecta las anchuras son $q_{ij}t+r_{ij}$.
Los términos independientes $r_{ij}$ pueden ser negativos.
Sin embargo, si $q_{ij}=0$, entonces $r_{ij}=X^0_{ij}>0$ es entero.

Sustituimos cada potencia $y^{ut+v}$ por $U^uV^v$ en los numeradores.
En un mínimo se usa la menor pareja $(u,v)$ en orden lexicográfico.
Esto da el mínimo exacto para $t$ suficientemente grande.
Las identidades bivariadas resultan de las igualdades de la firma.
También resultan comparando infinitos tiempos enteros tras limpiar denominadores.
Se admiten exponentes racionales y negativos en el anillo de Laurent correspondiente.

En $V=1$ queda el numerador matroidal asociado a los pesos $a_p$.
Los pesos nulos equivalen a eliminar sus clases al contar subconjuntos.
Si el soporte de $a$ no genera rango tres, el numerador se anula.
En efecto, ningún subconjunto de peso disponible genera el espacio original.
Si el soporte es una base, quedan tres clases independientes.
El numerador vale entonces $\prod_{p:a_p>0}(1-U^{a_p})$.
Las demás potencias relevantes provienen de pesos complementarios de rectas o puntos.
Sus pendientes son siempre sumas enteras parciales de $a$.

Las cajas con alguna pendiente nula desaparecen al evaluar en $V=1$.
Las restantes dan exactamente la unión de sus cajas de pendientes.
Para interpretar pendientes racionales, multiplicamos todas por un denominador entero común.
Si el numerador matroidal se anula, no hay ninguna caja con tres pendientes positivas.
Una unión no vacía tiene serie de Hilbert positiva.
Si el soporte es una base, todas las cajas positivas tienen idénticas pendientes ordenadas.
En efecto, sus esquinas distintas tendrían el mismo grado y producirían tipo mayor que uno.
El producto obtenido tiene tipo uno.
Los tres lados coinciden, salvo permutación, con los pesos positivos $a_p$.
Esto sigue comparando el menor exponente de los factores $1-U^d$ y dividiendo iteradamente.
Llamaremos principales a todas esas cajas, que pueden diferir en sus términos independientes.

Derivemos los numeradores respecto de $\log V$ y evaluemos en $V=1$.
El lado matroidal sigue teniendo sólo exponentes enteros en $U$.
La unión de las cajas principales también tiene esa propiedad.
Cada término suyo usa sumas parciales de las pendientes principales enteras.

Una caja con dos pendientes nulas, junto con sus intersecciones, tiene derivada cero.
La razón son los dos factores que se anulan en $V=1$.
Ocurre lo mismo al intersectar cajas de orientaciones delgadas distintas.
Así sólo restan cajas con exactamente una pendiente nula.
Fijemos su coordenada $j$, común a una orientación.
El ancho en esa coordenada es un entero positivo constante.
Para $h\ge1$, sea $E_h$ la unión de sus rectángulos transversales de pendientes.
Incluimos solamente cajas cuyo ancho constante alcanza $h$.
Sea $R$ la proyección de la caja principal de pendientes, o el conjunto vacío.
Escribamos $N_2$ para el numerador bidimensional de cualquier unión rectangular.

La contribución pendiente de esta orientación a la derivada es exactamente
$$-\sum_{h\ge1}\bigl(N_2(E_h\cup R)-N_2(R)\bigr).$$
En efecto, la derivada del factor $1-V^c$ vale $-c$.
Escribimos $c=\sum_{h=1}^c1$ antes de efectuar la inclusión-exclusión.
Para cada altura $h$, las intersecciones horizontales recuperan $E_h$.
Las intersecciones con cajas principales restan $E_h\cap R$.
Todas sus pendientes longitudinales son positivas, por lo que cubren cada altura fija.
La fórmula resulta de la aditividad del numerador de uniones.

Sea $(x_i,z_i)$ la frontera maximal de $E_h\cup R$, ordenada por $x_i$ creciente.
Las anchuras son estrictamente positivas y $z_i$ decrece estrictamente.
Cuando la unión es no vacía, su numerador vale
$$
1-U^{z_1}-U^{x_m}+\sum_{i=1}^mU^{x_i+z_i}
              -\sum_{i=1}^{m-1}U^{x_i+z_{i+1}}.
$$
Esto se obtiene cortando en franjas verticales consecutivas.
Cada esquina tiene suma $s$, salvo eventualmente la esquina de $R$, también entera.
Por tanto, lejos de exponentes enteros, todos los términos tienen el mismo signo.
El mismo signo vale en todas las orientaciones y todas las alturas.
El lado matroidal y las demás contribuciones carecen de exponentes fraccionarios.
Luego ningún extremo $z_1,x_m$ ni intersección $x_i+z_{i+1}$ puede ser fraccionario.

Tomemos $h=1$. Se presentan todas las cajas delgadas de esta orientación.
Ninguna esquina de pendiente total $s$ queda dominada por $R$.
Su suma es menor que $s$ cuando existe.
Las cajas de pendiente total $s$ sólo coinciden entre sí o resultan incomparables.
Como $z_1$ y $x_1+z_1$ son enteros, $x_1$ es entero.
Usando $x_i+z_{i+1}$ y $x_{i+1}+z_{i+1}$, obtenemos sucesivamente ambas coordenadas enteras.
Los segmentos, con dos pendientes nulas, tienen pendiente restante $s$, también entera.
Así toda dirección racional normalizada de esta firma tiene coordenadas enteras.

## Ancla efectiva

Si hubiera dos rumbos racionales normalizados distintos, tomaríamos combinaciones convexas racionales.
Alguna combinación tendría una coordenada fraccionaria, contradiciendo el lema.
Por tanto, el cono de recesión es nulo o tiene un único rayo.
En este último caso escribimos su generador como $(1,u)$ con $u$ entero.
Para cualquier vértice, su coordenada $t$ está acotada por $M$.
En efecto, seleccionamos $n$ restricciones activas independientes.
Su matriz integral tiene determinante no nulo, de valor absoluto al menos uno.
En Cramer reemplazamos la columna temporal por los términos independientes.
Cada término independiente tiene valor absoluto a lo sumo $W$.
Usamos $t\ge0$, de manera que esta restricción tiene término independiente nulo.
Cada fila restante tiene hasta seis signos de valor absoluto uno.
Esto vale porque cada exponente de caja usa hasta tres anchuras, una por coordenada.
Las sumas de fila y los órdenes también cumplen esta cota.
Expandimos por la columna reemplazada, cuyos $n$ términos están acotados por $W$.
Cada menor restante tiene filas con norma euclídea a lo sumo $\sqrt6$.
Por Hadamard, resulta $t\le nW6^{(n-1)/2}\le M$.
La cota es lineal en $W$.

El poliedro carece de rectas porque $t,X$ son no negativos.
Cada punto es combinación convexa de vértices más combinación cónica de rayos extremos.
Existe a lo sumo un rayo, normalizado con coordenada temporal uno.
Si $t\ge M+1$, su coeficiente es al menos uno.
Restar ese rayo o sumarlo conserva el poliedro y la integralidad.
Por tanto el mismo certificado produce certificados en los dos tiempos vecinos.
Hacia abajo iteramos hasta $A$ cuando partimos de cualquier $t\ge A$.
Hacia arriba podemos repetir el mismo rayo desde el ancla.
Así obtenemos la equivalencia anunciada. Además, consideremos todos los testigos en $A$.
Son finitos, pues sus anchuras no superan $sA+W$.
Cada testigo que participe en una firma no acotada se prolonga por su rayo.
Esas familias afines enteras producen todos los testigos para $t\ge A$. $\square$

## Controles y límites

tres_pendientes.py compara dos cómputos simbólicos independientes de la derivada.
Verificó 120 plantillas geométricas, incluidas 85 con pendientes fraccionarias.
También comprobó los 120 órdenes del uniforme ponderado $U_{3,5}$.
Allí las pendientes dominantes son $1,5,25$.
La revisión independiente rev_rayo_base.py verificó 550 plantillas con caja principal y 550 sin ella.
En cada grupo detectó las 434 con pendientes fraccionarias.

Para soportes crecientes de rango tres con más de tres clases, falta otro argumento.
Las cajas principales pueden tener pendientes fraccionarias y dar un numerador correcto.
El panal documentado en DESCENSO.md proporciona un caso concreto.
Tampoco demostramos que el ancla sea válida para toda simplificación.

## Todos los pesos del conjunto variable

La misma rigidez elimina las condiciones de congruencia incluso con parámetros independientes.
Sea $B$ cualquier conjunto colineal de clases, o cualquier subconjunto de una base.
Fijemos todos los pesos fuera de $B$ y variemos libremente los pesos $b\in\mathbb Z_{>0}^B$.

**Corolario.** La región de pesos certificados es una unión finita efectiva de
$P_i\cap\mathbb Z^B$, donde cada $P_i$ es un poliedro racional.
Cada pieza admite un testigo afín con coeficientes enteros en $b$.
Por tanto se decide simultáneamente la afirmación universal para todas estas multiplicidades.

**Prueba.** Fijemos una firma que tenga alguna solución entera positiva.
Exigimos ahora $b_p\ge1$ para las clases libres.
Escribamos $C$ para su cono de recesión proyectado a los parámetros $b$.
Sea $d\in C\cap\mathbb Z^B$, $d\ne0$.
Alguna dirección racional de la firma se proyecta en $d$.
Sumémosla repetidamente a la solución inicial.
El lema de pendientes, con $a=d$, prueba que sus incrementos de anchura son enteros.
Los pesos iniciales constituyen los términos independientes.
Dos levantamientos racionales diferentes admitirían una combinación racional de anchura fraccionaria.
Por densidad y racionalidad del poliedro, el levantamiento real también es único.
El parámetro cero únicamente admite incrementos de anchura cero.

El cono original es entonces el gráfico de una función $\Psi$.
La unicidad implica aditividad y homogeneidad en $C$.
Por diferencias extendemos $\Psi$ linealmente a $V=\operatorname{span}(C)$.
Para $z\in V\cap\mathbb Z^B$, elijamos un vector entero $u$ relativamente interior en $C$.
Para $m$ suficientemente grande, $mu$ y $mu+z$ pertenecen a $C$.
Sus imágenes son enteras y su diferencia coincide con $\Psi(z)$.
Por tanto $\Psi$ es entera en $V\cap\mathbb Z^B$.
Ese subretículo es saturado.
Completando su base a una base de $\mathbb Z^B$, extendemos $\Psi$ con coeficientes enteros.
Si $C$ es nulo, tomamos la extensión cero.

En toda la firma, la diferencia $e=X-\Psi(b)$ permanece acotada.
En efecto, se anula en cada dirección de recesión.
Su imagen es la envolvente convexa de las imágenes de los vértices.
Calculamos esa región acotada y enumeramos sus puntos enteros.
Para cada $e$ sustituimos $X=\Psi(b)+e$ en las desigualdades de la firma.
Esto produce un único poliedro racional ordinario en $b$.
Sus puntos enteros satisfacen todas las igualdades de numeradores y dan el testigo exhibido.
Inversamente, cada solución entera tiene uno de los errores enumerados.
Las firmas sin punto entero positivo se descartan mediante factibilidad lineal entera.
Hay finitas firmas, lo cual completa el procedimiento. $\square$

No afirmamos que los vértices de los poliedros $P_i$ sean enteros.
La propiedad demostrada concierne a sus puntos de retículo.
Para un conjunto libre arbitrario, sólo establecimos la descripción semilineal de SEMILINEAL.md.
