# Representabilidad y descenso de piezas rectangulares

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Candidato a mano. No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usá el modelo de [Abanicos y piezas de Ferrers](ABANICOS_FERRERS.md), §5.
Sea $N$ una matroide de rango tres con simplificación de puntos $p$.
Exigimos que no tenga lazos.
Sus clases paralelas tienen pesos $a_p$ y masa total $n$.
Estudiamos el dual de $N$.
Llamá $w_L$ a la masa de cada recta.
Usá $d_p$ para contar las rectas por $p$.
El tablero completo es $E_n=\{(u,v)\in\mathbb N^2:u+v\le n-2\}$.
Cada pieza tiene una esquina noreste $(y-1,z-1)$.
Su etiqueta es $y+z-2$ y debe crecer débilmente al norte y al este.
Una pieza es interior si su esquina está fuera de la diagonal $u+v=n-2$.
Su sitio es $(n-y-z,y,z)$.
Las piezas de la diagonal no aportan sitios.

**Teorema.** Supongamos que una partición monótona cumple el perfil (5) de Abanicos.
Exijamos que todas las piezas interiores sean rectángulos.
Las piezas de la diagonal pueden ser diagramas de Ferrers arbitrarios.
Entonces todo lado de rectángulo interior y toda coordenada de sitio es suma de pesos.
Se admiten repeticiones.
Si $n$ tiene representación única, cada sitio particiona los puntos en tres bloques.

El descenso del §5 conserva la condición rectangular.
En particular, basta encontrar esa clase de certificados para pesos de representación única.
La existencia para dichos pesos sigue abierta.

## 2. La contribución exterior

Usá $C_j=t^{j-2}R_j(1/t)$ con $R_j=\sum_{r=0}^{j-2}(r+1)t^r$ para $j\ge2$.
Ponele valor cero a $C_1$.
Entonces
$$
 (1-t)^2C_j=t^j-jt+j-1\qquad(j\ge1).
$$

Sea $F$ la unión de las piezas interiores.
Por monotonía, $F$ es un ideal de orden.
Equivale a la unión de los rectángulos $[0,y)\times[0,z)$ de todos los sitios.
En efecto, contiene cada esquina interior y todo lo que domina.
Cada celda interior pertenece a uno de esos rectángulos.
Hay al menos un sitio porque el certificado contiene el monomio uno.

Escribí las esquinas maximales de $F$ como $(y_i-1,z_i-1)$, para $1\le i\le k$.
Usá $0=y_0<y_1<\cdots<y_k$ y $z_1>\cdots>z_k>z_{k+1}=0$.
Poné
$$
 x_i=n-y_i-z_i\ (1\le i\le k),\qquad
 g_i=n-y_{i-1}-z_i\ (1\le i\le k+1).
$$
La contribución exterior al perfil es
$$
 \sum_{i=1}^{k+1} C_{g_i}-\sum_{i=1}^k C_{x_i}.                         \tag{1}
$$

Para verlo, considerá en $E_n$ los triángulos definidos por $u\ge y_{i-1}$ y $v\ge z_i$.
Su unión es $E_n\setminus F$.
En efecto, en la franja $y_{i-1}\le u<y_i$ la altura de $F$ es $z_i$.
Después de la última franja la altura es cero.
Cada celda exterior pertenece a un intervalo consecutivo de triángulos.
Basta sumar los triángulos y restar las intersecciones consecutivas.
La edad de cada celda exterior es $n-2-u-v$.
El triángulo $i$ da $C_{g_i}$ y su intersección con el siguiente da $C_{x_i}$.
Esto prueba (1).

Escribí $[j]$ para el vector unitario de índice $j$.
Para cada rectángulo interior $P$, denotá sus lados por $b_P,c_P$.
El perfil da el balance
$$
 \sum_P[b_P+c_P]+\sum_i[g_i]-\sum_P([b_P]+[c_P])-\sum_i[x_i]
 =\sum_L[w_L]-\sum_p(d_p-1)[a_p].                                      \tag{2}
$$
En efecto, multiplicá el perfil por $(1-t)^2$.
Cada rectángulo da $1-t^{b_P}-t^{c_P}+t^{b_P+c_P}$.
En (1) los términos lineales adicionales suman $-nt$, pues $\sum g_i-\sum x_i=n$.
La corrección por puntos da el mismo término en el objetivo.
Cancelalo y compará todos los coeficientes de grado positivo.

## 3. Descomposición de cada hueco

Cada $g_i$ es suma de un $x_j$ y uno o más lados de rectángulos interiores.
Para $i=1$, recorré horizontalmente la fila $z_1-1$.
La anchura $y_1$ es suma de lados completos y $g_1=x_1+y_1$.
Para $i=k+1$ recorré la columna $y_k-1$ y usá $g_{k+1}=x_k+z_k$.

Para $2\le i\le k$, escribí $A=y_{i-1}$ y $B=z_i$.
Considerá estos segmentos de celdas de $F$.

- El horizontal va de $(A,B-1)$ a $(y_i-1,B-1)$.
- El vertical va de $(A-1,B)$ a $(A-1,z_{i-1}-1)$.

Los últimos extremos terminan en la frontera de $F$.
Si el primero empieza al borde de una pieza, recorre lados completos.
Lo mismo vale para el segundo.
No pueden empezar ambos dentro de lados cortados.
Entonces los dos rectángulos iniciales contendrían la celda $(A-1,B-1)$.
Serían el mismo rectángulo y cubrirían también $(A,B)$, que está fuera de $F$.
Por tanto sirve alguna de las dos expresiones
$$
 g_i=x_i+(y_i-A)=x_{i-1}+(z_{i-1}-B).
$$
En cada descomposición válida los sumandos son positivos y estrictamente menores que $g_i$.

Por inducción creciente, (2) fuerza representabilidad de $b_P,c_P,x_i$ y $g_i$.
En efecto, para un hueco usá la descomposición anterior.
Para un lado o un $x_i$, su aparición negativa requiere una compensación.
Puede ser un peso original, un hueco o una suma de dos lados.
Un hueco de esa misma masa ya se descompuso en masas menores.
Los lados de una suma también son menores.
No se presupone unicidad.

## 4. Las tres coordenadas

Tomá un sitio $(x,y,z)$.
La fila $z-1$ desde cero hasta $y-1$ recorre lados horizontales completos.
Termina exactamente al final del rectángulo del sitio.
Así $y$ es suma de lados.
El mismo argumento vertical sirve para $z$.

Falta $x$ cuando $(y-1,z-1)$ no es maximal en $F$.
Marcá las cuatro celdas alrededor del vértice geométrico $(y,z)$.
La celda sudoeste pertenece al rectángulo del sitio.
Al menos una de las dos vecinas norte y este pertenece a $F$.

- Si la celda noreste no pertenece a $F$, usá cualquier vecina disponible.
  Su pieza continúa desde el vértice hasta su esquina por un lado completo.
- Si pertenece, su pieza no puede ocupar también ambas vecinas.
  En ese caso ocuparía la celda sudoeste.
  Si no ocupa ninguna, tiene vértice inferior izquierdo $(y,z)$.
  Avanzá hasta su esquina noreste por ambos lados completos.
- Si esa pieza ocupa también la vecina este, usá la vecina norte.
  Su pieza empieza a altura $z$ porque debajo está el rectángulo inicial.
  Termina en abscisa $y$ porque a su derecha está la pieza noreste.
  Avanzá verticalmente por toda su altura.
  Si la pieza noreste ocupa también la vecina norte, intercambiá los ejes.

Cada paso llega a otra esquina dominante aumentando la suma de coordenadas.
Tras una cantidad finita de pasos se alcanza una esquina maximal de $F$.
Así $x$ es el $x_i$ final más los lados recorridos.
La representabilidad queda probada en los tres ejes.

Si $n$ tiene representación única por los pesos, las representaciones de $x,y,z$ particionan los puntos.
En efecto, juntas representan $n$.

## 5. Descenso que conserva los rectángulos

Supongamos que hay $s$ puntos numerados desde cero.
Usá la [perturbación de Ciclos](DESCENSO_CICLICO.md), §4.
Poné $q=2^s$, $D=8nq$ y $a'_p=D a_p+q-2^p$.
La masa perturbada tiene representación única.
Tomá un certificado por piezas interiores rectangulares para los pesos perturbados.
Cada sitio particiona los puntos por el §4.
Aplicá coordenada a coordenada la función $c\mapsto\lfloor c/D\rfloor$.

El argumento del §4 de Ciclos conserva la serie y la pureza.
En efecto, cada mínimo coordenado de una intersección es masa de un subconjunto.
Todo exponente del numerador de esa intersección suma hasta tres mínimos.
La suma de las perturbaciones correspondientes es menor que $D$.
Así tomar la parte entera conmuta con las sumas necesarias y con los mínimos.
Aplicar la misma operación lineal al numerador de rectas recupera el numerador original.

Para conservar las piezas, usá intervalos semiabiertos en ambos ejes.
Redondeá por la misma regla los dos extremos de cada intervalo.
Todos los lados interiores superan $D$, pues son sumas positivas de pesos perturbados.
Ningún rectángulo interior desaparece.

La celda $(i,j)$ pertenece al rectángulo reducido exactamente cuando la celda
$$
 ((i+1)D-1,(j+1)D-1)
$$
pertenece al rectángulo original.
Esto vale por separado en los dos intervalos enteros.
Por tanto las piezas reducidas siguen siendo disjuntas.
Cubren exactamente la proyección del ideal reducido.
En efecto, el mismo criterio vale para los rectángulos $[0,y)\times[0,z)$ de los sitios.

La etiqueta de una pieza interior antes de reducir es $n'-2-x$.
Después es $n-2-\lfloor x/D\rfloor$.
La monotonía de estas etiquetas se conserva por la regla de las celdas.
Completá el resto del tablero con una pieza vertical por columna, terminada en la diagonal.
Todas reciben etiqueta $n-2$ y la monotonía continúa.
Las nuevas piezas interiores tienen exactamente las esquinas de los sitios reducidos.
Por Abanicos, su perfil es el buscado.
Así el descenso conserva la propiedad rectangular. $\square$

El mismo razonamiento permite dividir por cualquier divisor común de los pesos.
En ese caso los lados y las coordenadas son múltiplos del divisor.
Para los extremos de los intervalos basta restar el lado a la coordenada final.

## 6. Un ciclo estricto con piezas rectangulares y representación única

Tomá cinco puntos de pesos $A,B,C,D,X$.
Denotá cada punto por la misma letra que su peso.
Las rectas largas son $ABC$ y $ADX$.
Completá con los cuatro pares restantes.
Pedí $C<D$ y $X<B<X+D$.
Usá los siguientes sitios y piezas.
La última columna indica el vértice inferior izquierdo en coordenadas semiabiertas.

| Sitio | Lados | Inicio |
|---|---|---|
| $(X,A+B+C,D)$ | $C,D$ | $(A+B,0)$ |
| $(X,A+B,C+D)$ | $B,D$ | $(A,C)$ |
| $(B,A,C+D+X)$ | $A,D+X$ | $(0,C)$ |
| $(X+D,A+B,C)$ | $A+B,C$ | $(0,0)$ |

Las piezas llenan columnas de alturas $C+D+X,C+D,D$ sobre franjas de anchos $A,B,C$.
Son disjuntas.
Las etiquetas crecen débilmente al norte y al este por las desigualdades supuestas.
Completá el exterior por columnas hasta la diagonal.

Las primeras coordenadas de las esquinas maximales de la proyección son $B,X,X$.
Los huecos son $A+B,B+X,C+X,D+X$.
En (2) se cancelan $[A+B]$ y $[D+X]$.
Quedan los seis términos positivos
$$
 [C+D]+[B+D]+[A+D+X]+[A+B+C]+[B+X]+[C+X]
$$
y la resta de $[A]+2[B]+2[C]+2[D]+2[X]$.
Es exactamente el balance buscado.
La igualdad en las masas positivas recupera también el perfil completo.
En efecto, las expresiones multiplicadas por $(1-t)^2$ solo podrían diferir en una constante.
Al evaluar en uno, la constante es cero.

Ahora usá las comparaciones de [Ciclos](DESCENSO_CICLICO.md), §2.
El exponente $(X,A,C)$ es un ausente mínimo.
Los dos primeros sitios dan el primer lado.
El tercero y el cuarto dan respectivamente los lados segundo y tercero.
Ningún sitio cubre el exponente y cada lado es no vacío.
El primero gana al tercero por la segunda coordenada.
El tercero gana al segundo por la primera, pues $X+D>B$.
El segundo gana al primero por la tercera, pues $C+D+X>C+D$.
Hay ciclo estricto.

Por ejemplo, elegí $(A,B,C,D,X)=(16,30,24,31,28)$.
Estos pesos son $32-2^i$ para $0\le i\le4$, en algún orden.
La masa 129 tiene representación única.
En efecto, cualquier representación con $t$ sumandos exige una suma de potencias $32(t-4)-1$.
Por lo tanto $t\ge5$.
Agrupá pares de potencias iguales menores que 16.
Quedan una copia de cada potencia inferior y $2(t-5)+1$ copias de 16.
Los $2t-5$ sumandos finales no superan los $t$ iniciales.
Luego $t=5$ y no hubo agrupaciones.
Así la condición rectangular no excluye ciclos, ni siquiera bajo unicidad.

## 7. Control finito

El [programa](control_rectangulos_totales.py) produjo este [registro](rectangulos_totales.log).
Usá Python 3.12 y aserciones activas.

~~~sh
python3 -B control_rectangulos_totales.py
~~~

Para $3\le n\le7$ tomamos todos los conjuntos no vacíos de sitios.
Cada celda de $F$ recibe la mínima etiqueta de una esquina dominante.
Buscamos todas las particiones rectangulares interiores respetando esas etiquetas, incluidos los empates.
Con $n=7$ encontramos 80 551 particiones para 29 246 conjuntos.
Para cada partición comprobamos el balance izquierdo de (2) contra el ideal enumerado directamente.
Comprobamos también representabilidad de las coordenadas y lados usando los índices de coeficientes negativos.
Es un control más amplio porque el balance firmado puede no provenir de una matroide.

Probamos 120 descensos sobre uniformes de tres a seis puntos con pesos uno y dos.
Verificamos también las 30 permutaciones del ejemplo numérico que cumplen las desigualdades del §6.
Para todos esos descensos comprobamos el numerador por intersecciones antes y después de reducir.
Los controles no intervienen en las pruebas.
