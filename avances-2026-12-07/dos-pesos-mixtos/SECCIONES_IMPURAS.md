# Construcción y rigidez con secciones impuras

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos direcciones

Use la notación de [Secciones puras](SECCIONES_PURAS.md).
Los pesos enteros positivos $a_p$ de los puntos suman $n$.
La matroide simplificada tiene rango tres.
Trabajamos sobre un eje fijo de un ideal puro de grado $n-3$.
Las secciones perpendiculares pueden tener esquinas de grados distintos.

**Construcción candidata a mano.** Comience con dos o más puntos colineales.
Inserte los demás puntos de uno en uno.
La primera inserción debe dar rango tres.
El espesor de cada fila es el peso del punto que se inserta.
En cada fila calcule las masas de los grupos reales de la contracción sobre los puntos anteriores.
Para permitir secciones impuras, agregue una parte por esquina heredada.
Su masa debe ser exactamente la edad de esa esquina.
Si se satisfacen las condiciones geométricas del §2, la construcción certifica la serie requerida.

**Necesidad candidata a mano.** Suponga la unicidad de la representación de $n$ de [Secciones puras](SECCIONES_PURAS.md), (1).
Tome cualquier certificado puro, sin prescribir espesores ni secciones.
Suponga que cada espesor es una combinación entera no negativa de los pesos.
Entonces se recuperan necesariamente las inserciones y el balance de partes descritos arriba.
La hipótesis sobre los espesores vale si cada fila tiene alguna esquina efímera.
Se define abajo y no se exige para la construcción.

## 2. Esquinas, huecos y ventanas

Como antes, las filas agrupan secciones consecutivas iguales, desde los exponentes mayores del eje fijo.
El espesor $b_j$ es la cantidad de secciones iguales de la fila $j$.
Si hay $h$ filas, ponga
$$
 B=n-\sum_{j=1}^h b_j,\qquad M_j=B+\sum_{i<j}b_i .
$$
La fila $j$ ocupa el intervalo $[n-M_j-b_j,n-M_j)$ de exponentes.
En cada fila hay una o más esquinas.
Escriba sus coordenadas transversales aumentando ambos exponentes en uno.
En una fila de masa $M=M_j$, use el siguiente orden.
$$
 0=x_0<x_1<\dots<x_{k-1}<x_k=M,\quad
 M=y_0>y_1>\dots>y_{k-1}>y_k=0.
$$
Los extremos son auxiliares.
Cada esquina interior $(x_l,y_l)$ genera el rectángulo $[0,x_l)\times[0,y_l)$.

Ponga
$$
 \delta_l=M-x_l-y_l\quad(1\le l<k),\qquad
 u_l=M-x_{l-1}-y_l\quad(1\le l\le k).
$$
Llame edad a $\delta_l$ y hueco a $u_l$.
Tome $\delta_0=\delta_k=0$.
Se cumplen
$$
 u_l>\max(\delta_{l-1},\delta_l),\qquad
 \sum_l u_l=M+\sum_{l=1}^{k-1}\delta_l.                                 \tag{1}
$$
En efecto, $x_l-x_{l-1}=u_l-\delta_l$ y $y_{l-1}-y_l=u_l-\delta_{l-1}$.
Por estas fórmulas, cualquier lista entera con edades no negativas y (1) reconstruye las esquinas.

**Condiciones geométricas.**
Asocie a cada esquina interior el intervalo $[x_l,M-y_l]$ de longitud $\delta_l$.

- Cada fila contiene al menos una esquina nueva, de edad cero.
- Cada esquina de edad positiva debe coincidir en $(x,y)$ con una esquina de la fila anterior.
  La primera fila carece de edades positivas.
  Esta coincidencia aumenta la edad exactamente en el espesor anterior.
- Cada intervalo $[x,q]$ de la fila $j<h$ requiere un intervalo siguiente contenido en $[x,q+b_j]$.

La última condición expresa la dominación de esquinas, pues $M_{j+1}=M_j+b_j$.
Por tanto las secciones crecen por inclusión en el orden de inserción.
Se obtiene un ideal de orden.
Una esquina de edad positiva se prolonga hacia la fila anterior.
No puede dar un maximal global.
Cada esquina nueva da, en el exponente mayor de su fila, un maximal de grado $n-3$.
En efecto, su grado es $(n-M_j-1)+(x_l+y_l-2)=n-3$.
Esto demuestra la pureza.

Recíprocamente, todo ideal de orden puro de ese grado satisface estas condiciones.
Las esquinas tienen grado global a lo sumo $n-3$, luego edades no negativas.
Al pasar hacia exponentes mayores, alguna esquina desaparece al terminar cada grupo de secciones iguales.
Esa esquina da un maximal global y tiene edad cero.
Una esquina de edad positiva debe sobrevivir en la sección anterior.
De lo contrario sería maximal global de grado menor.
Debe seguir siendo esquina por la inclusión de las secciones.
La condición de intervalos equivale precisamente a esa inclusión entre filas consecutivas.

Cada esquina aparece en una fila de nacimiento $i$ y permanece hasta cierta fila $t\ge i$.
Al desaparecer, queda dominada estrictamente y no puede volver.
Su duración es $\ell=\sum_{j=i}^t b_j$.
Su edad en la fila $j\in[i,t]$ es $\sum_{r=i}^{j-1}b_r$.
Una esquina es **efímera** si $t=i$, incluyendo el caso de nacimiento en la última fila.

## 3. El balance por fila basta

Escriba $[v]$ para el vector de masa $v>0$ y ponga $[0]=0$.
Compare los coeficientes de $t^{n-v}$ en $1-(1-t)^3H$ para $1\le v\le n$.
Para la escalera de una sección, con serie $E_j$, la suma de los rectángulos da
$$
 (1-t)^2 E_j
 =1-\sum_{l=1}^{k}t^{M_j-u_l}+\sum_{l=1}^{k-1}t^{M_j-\delta_l}.
$$
En efecto, los exponentes con coeficientes negativos son $x_{l-1}+y_l$.
Los positivos de las esquinas son $x_l+y_l$.
Multiplique por $t^{n-M_j-b_j}(1-t^{b_j})$ y sume.
Aparece el término inicial $[B]$ por telescopaje.
Cada fila aporta además
$$
 \sum_l([u_l+b_j]-[u_l])
 -
 \sum_{l=1}^{k-1}([\delta_l+b_j]-[\delta_l]).                          \tag{2}
$$

Exija en cada fila que la lista de huecos, sin atender al orden, sea
$$
 \{\text{masas de los grupos reales}\}\ \uplus\
 \{\delta_l:\delta_l>0\}.                                              \tag{3}
$$
La unión cuenta multiplicidades.
Por tanto cada edad positiva se cancela con un hueco en (2).
Quedan los grupos reales y una resta $[b_j]$ por esquina nueva.
La cantidad de esquinas nuevas es la de grupos reales menos uno.
Así se obtiene exactamente el balance de una pila real.
La prueba por rectas de [Secciones puras](SECCIONES_PURAS.md), §2, da la serie requerida.
No se necesita unicidad de masas para esta dirección.

## 4. Descomposición de los espesores y huecos

Suponga ahora que tenemos un certificado y que se cumple la unicidad
$$
 \sum_p c_p a_p=n,\quad c_p\in\mathbb Z_{\ge0}
 \quad\Longrightarrow\quad c_p=1\quad\text{para todo }p.                \tag{4}
$$
En (2), la contribución de la edad telescopa desde el nacimiento hasta la desaparición.
Con una duración por esquina nacida, el balance completo es
$$
 [B]+\sum_{j,l}[u_{jl}+b_j]-\sum_{j,l}[u_{jl}]-\sum_{q}[\ell_q]
 =\sum_L[w_L]-\sum_p(d_p-1)[a_p].                                      \tag{5}
$$
Aquí $q$ recorre las esquinas distintas, $w_L$ es la masa de cada recta
y $d_p$ cuenta las rectas incidentes en $p$.

Llame representable a una masa que suma pesos con posibles repeticiones.
Si toda fila tiene una esquina efímera, todo espesor aparece entre las duraciones.
Entonces $B$, los espesores y los huecos son representables.
En efecto, razone por inducción creciente sobre la masa.
$B$ es suma de los huecos menores de la primera fila, que carece de edades positivas.
Cada masa negativa de hueco o duración en (5) debe compensarse.
Debe ser un peso, $B$ o una suma $u_{jl}+b_j$ de ingredientes menores.
Si los espesores ya son representables por hipótesis, el mismo argumento se aplica a $B$ y los huecos.

Así $B$ y los espesores particionan los puntos en conjuntos $A,P_1,\ldots,P_h$, respectivamente.
En efecto, sus representaciones suman $n$ y se aplica (4).
Cada masa de subconjunto tiene representación única incluso con repeticiones, completando con el complemento.
Las duraciones y las edades positivas corresponden a uniones de bloques consecutivos $P_j$.

Además, cada suma $u_{jl}+b_j$ es masa de un subconjunto.
Para verlo, proceda en orden decreciente de la suma.
Por (5), debe ser masa de recta, una duración o un hueco.
En este último caso, dicho hueco interviene en otra suma estrictamente mayor.
Por inducción, esa suma representa un subconjunto.
Al descomponerla en hueco y espesor, (4) fuerza disjunción.
Por tanto el hueco representa también un subconjunto.
El mismo argumento muestra que cada suma $u_{jl}+b_j$ representa $U_{jl}\cup P_j$,
donde el hueco corresponde a $U_{jl}$ disjunto de $P_j$.
Podemos leer (5) sobre subconjuntos de puntos.

## 5. Exclusión de los puntos futuros

Ponga $S_j=A\cup\bigcup_{i<j}P_i$.
Sea $C_{jq}$ el conjunto de la edad positiva de una esquina heredada $q$ de la fila $j$.
Si nació en la fila $i$, entonces $C_{jq}=\bigcup_{i\le r<j}P_r\subseteq S_j$.
No sabemos todavía si $U_{jl}\subseteq S_j$.

Probemos esa inclusión por inducción en $j$.
Tome $p\in S_j$ y $v\in P_j$.
En (5), sume los coeficientes de los subconjuntos que contienen ambos puntos.
A la derecha resulta uno por la única recta que los contiene.
Las filas anteriores no contribuyen por inducción, pues sus sumas no contienen $v$.
Las filas posteriores cancelan sus términos de suma y hueco, pues no incorporan a $p$ ni a $v$.
Una duración contiene ambos puntos exactamente cuando su esquina está heredada en $j$ y su edad contiene a $p$.
Si $p\in A$, ambos requisitos de pertenencia del punto anterior son imposibles.
Se deduce
$$
 \#\{l:p\in U_{jl}\}=1+\#\{q:p\in C_{jq}\}.                            \tag{6}
$$
Multiplique (6) por $a_p$ y sume sobre todos los anteriores.
A la derecha se obtiene $M_j$ más la suma de las edades positivas.
Por (1), eso agota la suma de todos los huecos.
Ningún punto futuro puede pertenecer a un hueco.
Esto prueba la inclusión, también para la primera fila.

## 6. Recuperación de las filas reales con sus edades

En la primera fila, (6) muestra que los huecos particionan $A$.
Hay al menos dos huecos, luego $|A|\ge2$.
Las ternas de $A$ son colineales por (5).
En efecto, solo contribuye $[B]$ porque las duraciones no tocan $A$.

Si $P_j$ tiene dos puntos distintos, júntelos con cualquier punto de $S_j$.
En (5), las sumas de la fila aportan los huecos que contienen al punto anterior.
Las duraciones restan las edades positivas que lo contienen.
Las demás filas dan cero neto.
Por (6), la terna queda en una sola recta.
Esto sitúa todos los puntos anteriores sobre la recta de los dos nuevos.
Todo otro punto nuevo pertenece también a ella, aplicando el argumento al primer nuevo y a ese otro.

En la primera fila, dos anteriores de distintos huecos y cualquier punto nuevo no son colineales.
Así lo da (5) para esa terna.
No hay duración que contenga puntos de $A$.
Por tanto $P_1$ es unitario en cantidad de puntos y $A\cup P_1$ tiene rango tres.
En las filas siguientes $S_j$ ya tiene rango tres.
Por ello ningún $P_j$ puede contener dos puntos.

Finalmente, sea $v$ el único punto de $P_j$.
Para cada subconjunto no vacío $Y\subseteq S_j$, aplique (5) a los conjuntos que contienen $Y\cup\{v\}$.
Las filas anteriores no contribuyen y las posteriores cancelan sus términos.
Las duraciones contribuyen con las edades que contienen $Y$.
Se obtiene
$$
 \#\{l:Y\subseteq U_{jl}\}
 =\#\{L:v\in L,\ Y\subseteq L\}
  +\#\{q:Y\subseteq C_{jq}\}.                                        \tag{7}
$$
El primer término derecho cuenta grupos reales que contienen $Y$.
Cada grupo es la intersección no vacía con $S_j$ de una recta por $v$.
Las cuentas de superconjuntos determinan las multiplicidades exactas.
Basta proceder desde los conjuntos de mayor tamaño y restar sus contribuciones.
Como no hay huecos ni edades positivas vacías, (7) recupera exactamente (3).
Queda probada la necesidad bajo las hipótesis del §1. $\square$

## 7. Separar un grupo conservando una esquina

Suponga que el grupo inicial de la fila nueva mide $z+b$.
El espesor anterior es $b$ y la fila anterior tiene un corte puntual en $z$.
Escriba $v_1,\ldots,v_r$ para las otras masas reales.
Si $v_1>b$, use los huecos
$$
 z+b,\quad v_1,\ldots,v_r,\quad b.
$$
Conserve la esquina anterior de corte $z$, ahora con intervalo $[z,z+b]$.
Las demás esquinas son puntuales en
$$
 z+v_1,\quad z+v_1+v_2,\quad\ldots,\quad z+v_1+\dots+v_r.
$$
La desigualdad $v_1>b$ garantiza (1).
El hueco final cancela la edad $b$.
Así se cumple (3).
Queda verificar que todos los intervalos anteriores estén cubiertos.
Esta operación puede utilizarse en cualquier fila, comprobando también las ventanas posteriores.

### Aplicación al plano afín con último centro prescrito

Tome la configuración de [Dos ejes en el plano afín](AG_DOS_EJES.md), §1.
Sus ternas son
$$
 012,036,048,057,138,147,156,237,246,258,345,678 .
$$
El centro final es $4$, con peso positivo arbitrario.
Para evitar confundir la masa de fila con el parámetro, escriba $d\ge100$ y $T=d^2$.
Use los pesos de referencia
$$
 (A_0,A_1,A_2,A_3,A_5,A_6,A_7,A_8)=
 (2T+14d+1,2T+14d,2T+10d,2d+2,2d,2T+6d,2T,2T+2d).
$$
Permitimos en todos esos puntos pesos enteros positivos con
$$
 |a_i-LA_i|<L/8\quad(i\ne4)
$$
para algún $L>0$.
En las palabras siguientes, $[I]$ indica la suma de pesos del conjunto $I$.
El símbolo $[0]$ indica aquí el peso del punto cero.

Empiece con $5,3$.
Hasta insertar el punto cero, use secciones puras.
La segunda columna indica los grupos reales en orden.
La tercera enumera sus cortes.
La última elige los intervalos siguientes que prueban las ventanas.

| Centro | Grupos | Cortes | Testigos siguientes |
|---|---|---|---|
| 7 | 5, 3 | 5 | 5 |
| 8 | 5, 3, 7 | 5, 35 | 5, 35 |
| 6 | 5, 3, 78 | 5, 35 | 37, 37 |
| 2 | 37, 58, 6 | 37, 3578 | 378, 35678 |
| 1 | 7, 38, 56, 2 | 7, 378, 35678 | 8, 35678, 35678 |
| 0 | 8, 57, 36, 12 | 8, 578, 35678 | intervalo heredado, 178, 13578 |

Para el centro $4$, los grupos reales son $08,17,35,26$.
Aplique la operación del inicio de este apartado con $z=a_8$, $b=a_0$.
La desigualdad $[17]>[0]$ tiene margen $2T-1$ en la referencia.
Los huecos son $08,17,35,26,0$.
El primer intervalo es $[a_8,a_8+a_0]$.
Los otros tres son puntos situados en $[178]$, $[13578]$ y $[1235678]$.

Para las ventanas entre cortes puntuales, reste el corte anterior al testigo.
Los avances en los pesos de referencia son los siguientes.

| Centro anterior | Avances | Espesor anterior |
|---|---|---|
| 7 | $0$ | $2T$ |
| 8 | $0,0$ | $2T+2d$ |
| 6 | $2T+2,2T-2d$ | $2T+6d$ |
| 2 | $2T+2d,2T+6d$ | $2T+10d$ |
| 1 | $2d,2T+8d,0$ | $2T+14d$ |
| 0 | heredado, $2T+12d,8d$ | $2T+14d+1$ |

Todos los ceros proceden de sumas idénticas.
La ventana heredada se conserva exactamente.
Los demás márgenes son mayores que uno en la referencia.
Cada margen compara dos masas de subconjuntos de los ocho puntos.
Tras multiplicar por $L$, la perturbación total de cada comparación es menor que $L$.
Así se conservan todas las desigualdades.

Se obtiene un certificado con último espesor $a_4$ en todo el cono.
La última sección tiene una sola esquina heredada.
La nota citada excluye toda pila real con ese último centro.
Tras levantar los pesos de referencia por [Secciones puras](SECCIONES_PURAS.md), §5, la construcción sigue funcionando.
En efecto, cada perturbación es menor que $2^9$, y $L=n2^9$ con $n>8$.
Para estos pesos levantados no hay PVE con el mismo último espesor.
Es una separación estricta con centro prescrito.
El plano sí admite pilas reales con otro orden.

## 8. Control finito

El [programa](control_secciones_impuras.py) produjo este [registro](secciones_impuras.log).
Use Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B control_secciones_impuras.py
~~~

Generamos todos los ideales puros no vacíos de grado final hasta tres en tres variables.
Recuperamos las filas desde las cajas.
Comparamos el balance telescópico con inclusión y exclusión directa sobre las intersecciones de cajas.
De 1094 ideales, 376 presentaron alguna esquina heredada sobre el eje fijado.

Para el plano probamos $d=100,101,200,1000$ y $f=1,d,d^4$.
En cada caso usamos la referencia, su levantamiento y diez perturbaciones dentro del cono.
Los 144 ejemplos tienen 16 maximales y una sola esquina heredada.
Se verificó la composición con edades de cada fila.
También comparamos el numerador de las cajas con el numerador de rectas.
Estos cálculos no intervienen en las pruebas.
