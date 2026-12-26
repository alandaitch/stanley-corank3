# Agrupación de rayos en el primer piso

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Una pared adicional

Sea $Q$ simple de rango tres en $n$ puntos.
Fije un ideal puro $G$ con la serie del dual de $Q$.
Suponga que su proyección sobre $xy$ es pura de grado $n-3$.
Es el primer piso, en $z=0$.
Escriba esa proyección como escalera de una composición $\pi=(h_1,\ldots,h_m)$ de $n-1$.
Un corte propio $b$ da el rectángulo
$$
                   0\le x<b,\qquad 0\le y<n-1-b.
$$
Se toman todos los cortes correspondientes a los maximales del primer piso.
Así $m\ge2$.

Agregue un punto $r$ en una extensión simple del mismo rango.
Sus rayos agrupan los puntos de $Q$ con tamaños $R=(g_1,\ldots,g_f)$ de suma $n$.
Queremos una pared $B$ en $xy$, como en [Cubo](../h-salto/CUBO.md).
Esto significa lo siguiente.

- Es un ideal con la serie del dual de la contracción de $r$.
- Contiene al primer piso de $G$.
- Cada maximal de $B$ inferior en grado a $n-2$ está en el primer piso.

**Criterio candidato a mano.**
Existe tal pared exactamente cuando los rayos pueden distribuirse en $m$ listas.
La suma de los tamaños asignados a cada lista $i$ puede llegar hasta $h_i+1$.

Opcionalmente fije un rayo de tamaño $u$ y otro distinto de tamaño $v$.
Puede fijarse solo uno o ninguno.
Si se fija $u$, exija que la proyección de $B$ sobre $y$ mida $n-u$.
Si se fija $v$, exija que su proyección sobre $x$ mida $n-v$.
El criterio sigue siendo exacto asignando esos rayos a la primera y última listas respectivamente.

**Demostración.**
Las alturas $b_x$ de $B$ para $x=0,\ldots,n-1$ definen los enteros
$$
              j_x=n-1-x-b_x .
$$
Por la serie, el grado máximo es $n-2$, luego $j_x\ge0$.
La condición de ideal es $j_{x+1}\ge j_x-1$ y se tiene $j_{n-1}=0$.
Ponga $[n]_t=1+\cdots+t^{n-1}$.
Entonces
$$
           (1-t)H_B(t)=[n]_t-\sum_{x=0}^{n-1}t^{n-1-j_x}.
$$
Compare con la escalera pura de las partes $R$.
En ella cada tramo de tamaño $g$ da los valores $g-1,\ldots,0$.
Así la serie requerida equivale a tener el multiconjunto de todos esos descensos.
Esto es la descripción por torres de [Rayos](../../avances-2026-11-29/rayos/RESULTADO.md), §9.

Parta las primeras $n-1$ columnas en tramos de tamaños $h_i$.
Dentro de cada tramo la inclusión exige las cotas respectivas
$$
                        j_x\le h_i,h_i-1,\ldots,1.                    \tag{1}
$$
En efecto, para un tramo terminado en el corte $b$, la altura proyectada es $n-1-b$.
Esto incluye el último tramo, terminado en $n-1$.
Cuando $j_x>0$ y $j_{x+1}\ge j_x$, cae la altura.
La columna da un maximal deficiente, por lo que en (1) debe haber igualdad.
Esa igualdad no permite tal paso dentro del tramo, pues la cota siguiente es menor.
Así todo valor positivo interior debe bajar exactamente uno al pasar a la columna siguiente.
Al final del tramo todo valor positivo es uno y cumple automáticamente la igualdad.

Separamos los descensos completos, contando cada cero suelto como un descenso de tamaño uno.
Si el tramo termina en uno, añada un cero ficticio para terminar ese descenso.
El multiconjunto de términos positivos determina los tamaños de todos los descensos no unitarios.
En efecto, la multiplicidad del valor $j>0$ es la cantidad de tamaños mayores que $j$.
Así cada descenso no unitario corresponde a un rayo de $R$.
El coste de los asignados al tramo $i$ no supera $h_i+1$.

El largo $n-u$ en $y$ fija $j_0=u-1$.
Para $u>1$ el primer descenso usa ese rayo.
Para $u=1$ reserve su cero inicial.
El largo $n-v$ en $x$ exige exactamente $v$ columnas finales de altura cero.
Sus términos son $v-1,\ldots,0$.
Si $v>1$, el término anterior es estrictamente menor que $v$.
Ese descenso no puede empezar antes del último tramo.
En efecto, antes de su último uno todos sus términos positivos superan uno.
El último uno ocupa la columna $n-2$.
El cero terminal representa el añadido ficticio de ese último tramo.
Para $v=1$ reserve en cambio el cero terminal como rayo unitario del último tramo.
En ese caso $j_{n-2}=0$ y hay sitio para ese rayo adicional.
Todas las unidades no reservadas caben por capacidad total.

Recíprocamente, ordene cada lista con los extremos prescritos si existen.
Escriba sus descensos completos.
Si llenan $h_i+1$ posiciones, quite el último cero.
Si sobran posiciones hasta $h_i$, llénelas con ceros.
En el último tramo con $v$ prescrito, termine siempre con su descenso sin el cero.
Ponga las posiciones sobrantes antes de ese descenso.
Esto vale también para $v=1$.
Agregue por fin un cero en la columna $n-1$.

Las entradas positivas conservan sus multiplicidades.
Como la longitud total es $n$, también los ceros tienen la multiplicidad correcta.
Se cumplen (1), la regla de descenso y la cobertura de maximales deficientes.
Las alturas son no negativas por el descenso hasta el cero final.
Si $v>1$ el término anterior al descenso final es cero o uno.
Si $v=1$, el tramo final de $\pi$ termina en cero.
En ambos casos la proyección en $x$ tiene la longitud prescrita.
La de $y$ resulta de la primera entrada cuando se exige. $\square$

**Parejas y unidades.**
Basta asignar los rayos de tamaño al menos tres y los extremos prescritos.
Sean $c_i$ las capacidades restantes y $P,D$ las cantidades pendientes de parejas y unidades.
Se tiene $\sum c_i=2P+D+m-1$.
Por ello $\sum\lfloor c_i/2\rfloor\ge P$.
En efecto, al redondear se pierden hasta $m$ unidades de capacidad y $2P$ es par.
Luego caben también las unidades.

## 2. Un primer piso que requiere pared impura

Use siete puntos con dos rectas disjuntas de tamaño tres.
Las demás son ordinarias.
Agregue el centro $r$ a ambas rectas.
Sus rayos tienen tamaños $3,3,1$.
Para $Q$ tome el primer piso de composición $(2,2,1,1)$.
Use los pisos siguientes de masas $5,4,3,2$ con solo unos.
Los cortes omitidos inicialmente son aislados, por lo que vale la ventana de uno.
El balance da la serie correcta por el Lema 0 de Rayos.
En efecto las únicas partes no unitarias requeridas son dos doses.

Las capacidades $3,3,2,2$ admiten los tres rayos.
Una pared pura tendría cortes dados por alguna permutación de $3,3,1$.
En efecto sus valores positivos siempre descenderían hasta cero.
Sus posibles conjuntos de cortes son $\{3,6\},\{3,4\},\{1,4\}$.
Cada corte $b=2,4,5$ del primer piso necesitaría un testigo en $[b,b+1]$.
Ninguno de esos tres conjuntos sirve.
Por ejemplo la torre $2,1,2,1,0,0,0$ realiza una pared impura.
El ejemplo fija el primer piso y no prohíbe cambiarlo.

## 3. Dos paredes con control del primer piso

Usamos [Tres colas](TRES_COLAS.md), en adelante TP.
Usamos también sus referencias DC, TC y DP.
El presente refuerzo evita recurrir a argumentos con saltos ascendentes en un extremo.

**Lema candidato asistido por cómputo.**
Sean $p,q$ dos centros adicionales al núcleo $Q$.
Conserve las listas y símbolos de TP, §1.
Para $F=P,S$ ponga $m(F)=\max F$.
Ambas listas son no vacías porque $Q$ tiene rango tres.
Elija los ejes $x,y,z$ para $p,q$ y la altura de piso respectivamente.
Se obtienen el núcleo y las dos paredes de TP con estas propiedades.

1. La proyección sobre $xy$ es pura de grado $n-3$.
   Su composición $\pi$ tiene máximo $M-1$ y extremos
   $h_1\ge m(P)-1,\ h_m\ge m(S)-1$.
2. La pared de $p$ sobre $yz$ alcanza longitud $n-m(P)$ sobre $y$.
   La de $q$ sobre $xz$ alcanza $n-m(S)$ sobre $x$.
   Sobre $z$ se conservan los requisitos de su arista común.

**Prueba.**
Basta emplear los pagos por cadenas, con las fusiones de parejas finales que se indiquen.
En efecto, las composiciones dan la pureza del primer piso.
Las torres de TC empiezan con el mayor valor disponible.
Si la lista tiene máximo dos, empiezan con el par $1,0$.
Si solo tiene unos, empiezan con cero.
Esto da las dos longitudes prescritas y, por inclusión, las dos cotas extremas.
Intercambie los ejes horizontales cuando haga falta para que $P$ controle la primera parte.
El tamaño máximo en el primer piso es $J+1=M-1$.
Para $J\ge2$ la demanda positiva $R_J$ requiere una cadena de $J$ niveles.
Esta aparece ya en el primer piso.
Ninguna fusión posterior toca las partes de tamaño superior a uno.
En $J=1$ usaremos cadenas sin rebaja.
En $J=0$ solo se necesitan unos.

Para $\max(s,t)\le b$ use TC con las cadenas de DP.
Si $s=t=0$ sirven las cadenas ordinarias de D′ y las torres de ceros y unos.
En lo siguiente suponemos $b<\max(s,t)$.
Hay dos casos, según la condición (1) de DC.

**Caso en que se cumple la condición.**
Use DC para $b\ge2$.
Para $b=1$ sirve la misma prueba sin rebaja.
En efecto $J\ge2$ y
$$
 C+W+T\le (J-1)^2+2(J-1)+\sqrt{2E}\le E
$$
con los símbolos de DC.
Se usa $E\ge (J+1)^2+1$.
La capacidad de DC, §2, mantiene su prueba pues $\max(s,t)>b$.
Solo queda el nivel uno después de las reservas.
Así no hay comparaciones entre niveles sucesivos.
La cuenta del supuesto fallo de DC, §5, usa $b=1$ sin cambios.
En el ajuste de la segunda pared tampoco hay dos salidas sucesivas en el prefijo.

Para $b=0$ pague todo con $\lambda_i=D_i$ y $\mu_i=U_{i+1}(P)$.
Cada cadena duplica su primera etiqueta si existe.
Desde el largo $x$ hay hasta $J\le K-2$ etiquetas de $\lambda$ antes de duplicar.
La otra cadena pide hasta $(k-x-1)^+$ antes de duplicar por DC, (2).
Ambas caben entre $K+k-x$ filas incluso con las duplicaciones.
Las torres se ajustan como en DC, §6, sin prefijo de descensos completos.

**Caso en que falla la condición.**
TP ya sirve para $b\ge4$.
Extendemos esa construcción a $0\le b\le3$ con las precisiones siguientes.
El índice de falla $\chi$ satisface $\beta_\chi<\chi$ y $\beta_\chi\ge1$ como en TP, §2.
Por eso $\chi\ge2$ y ahora tenemos
$$
         b< e\le\chi,\qquad s\ge\chi,\qquad u\ge\chi+1,\qquad J\ge3,
$$
con $u$ en el sentido local de TP.
Para TP, (4), use los dos rayos de tamaño al menos $\chi+2$.
Con $v=\beta_e$ resulta
$$
          k-Y_e\ge ev-\binom v2+2(\chi+1-v)\ge 3e.
$$
Si $v<e$, reemplace $\chi$ por $e$ y compruebe los extremos $1,e-1$.
Si $v=e$, use $\chi\ge e+1$.
En la capacidad de TP, §2, hay una precisión para $x\ge K-2$ y $y\ge2e$.
La cota $i\le y/2$ es directa para $i\le e$.
Para $i>e$ vale $K-i-1<K-2$ incluso si $e=1$.
Los demás argumentos de TP, §§2–5 y 8, no necesitan $e\ge5$.
El caso $a=0$ termina antes de los presupuestos, al igual que $l=0$.

**Presupuestos ampliados.**
Para $l>0$ compruebe también TP, (14), en $3\le J\le5$.
Para $l\ge2$ se tiene $a\ge2$ y $J\ge4$.
En TP, §7, use cuatro rectas con coste adicional $(s-5)^+$ para la de $S$.
Por eso reemplace $F_4$ por
$$
                         F'_4=F_4-(5-s)^+ .
$$
En tres rectas $s\ge3$ permite usar $F_3$ sin cambio.
Para $J\ge256$ aún vale
$$
                    (3E_0+2F'_4)/5-\sigma\ge(3J^2-\sigma)/5,
$$
pues antes de dividir entre cinco sobraban al menos $2J+18$.
Para $6\le J<256$ repita el control de TP, (16), con $F'_4$.
Amplíe los intervalos a $a+1\le s\le J,\ a+2\le u\le J$.
Bastan los extremos porque $F'_4$ es cóncava en $s$ y las demás dependencias son afines.

Para $J=4,5$ use directamente la fórmula de $\delta$ en TP.
Con $G,T,z$ como en TP, §§4 y 7, ponga
$$
 \delta_*=\max(0,\lceil(G+T-E)/2\rceil),\qquad
 B_*=\max\left(2a+1,
 \begin{cases}
      \lceil(F'_4-E)/5\rceil & t\ge a,\\
      \lceil(F_3-E)/2\rceil & t<a .
 \end{cases}\right)
$$
Entonces $\delta\le\delta_*$ por TP, (15), y $B\ge B_*$ por incidencias.
Para $E\ge200$ se anula $\delta_*$ pues $G\le75$ y $T\le2+\sqrt{3E}$.
Por debajo compruebe TP, (12), con $\delta_*,B_*$ cuando $\delta_*>0$.
Use $2\le a\le J-2$ y todos los enteros de los nuevos intervalos.
Recorra $0\le t\le J$ y empiece $E$ en el mínimo de TP, §6.
Allí corresponde $g=\min(2,3J-s-z-u)$.
Los controles enteros de §5 verifican estas tres ampliaciones.
Así se completan las construcciones por cadenas. $\square$

## 4. Aplicación a tres centros independientes

Sea $N$ simple de rango tres, con tres centros independientes $p,q,r$.
El núcleo $Q$ de los demás puntos tiene rango tres.
Use pesos propios enteros positivos en cada centro y peso común entero positivo en $Q$.
Llame $d,u,v$ a las cantidades de puntos de $Q$ en $pq,pr,qr$, respectivamente.
En este apartado $u$ recupera el significado del §1.

Elija los nombres de modo que un rayo máximo entre $p,q$ salga de $p$.
Pida además que pueda apartarse un rayo de ese tamaño distinto de $pr$.
En los rayos de $p,q$ solo contamos puntos de $Q$.
Use las listas $P,S$ del §3.
Aparte ese rayo en $p$ y el común en $q$.
Ponga
$$
             C_p=\max(2,m(P)),\qquad C_q=\max(2,m(S)).
$$
Se tiene $C_p\ge u,\ C_q\ge v$.
Llamaremos privados a los rayos de $r$ distintos de $pr,qr$.
Retenga solo los privados de tamaño al menos tres.

**Teorema candidato asistido por cómputo.**
Basta uno de los dos criterios siguientes para Stanley en el dual de la expansión.

1. Se pueden repartir los tamaños retenidos entre dos listas de capacidades $C_p-u,C_q-v$.
   Se permite dejar algunos tamaños sin repartir bajo la condición (2) de abajo.
2. Se pueden repartir todos los tamaños retenidos para cada par de capacidades
   $$
                     (M-u,C_q-v),\qquad (C_p-u,M-v).
   $$
   Los repartos pueden diferir.

Para la salvedad del primer criterio, siga usando $R_i$ para las demandas de TP.
Para cada $g\ge3$ cuente los retenidos de tamaño al menos $g$ aún sin repartir.
Pida que esa cantidad no supere
$$
              \left(\left\lceil\frac{R_{\max(2,g-2)}}k\right\rceil-2\right)^+ .
                                                                        \tag{2}
$$

**Prueba.**
Aplique §3 a $Q$ y los centros $p,q$.
El primer tramo admite masa $C_p$ y el último admite masa $C_q$.
Asigne $u$ al primero y $v$ al último cuando sean positivos.
Para el primer criterio ponga en ambos tramos los privados indicados.
Para (2) use los tramos interiores.
En efecto, una demanda $R_i$ con $i\ge2$ no se rebaja en las pruebas de §3.
Cada cadena paga hasta $k$ en ese nivel.
Por tanto hay al menos $\lceil R_i/k\rceil$ partes iniciales de tamaño al menos $i+1$.
Hasta dos de ellas son extremas.
Por (2) alcanza asignar cada privado sobrante a un tramo interior distinto.
Se procede por tamaños decrecientes.

En el segundo criterio alguna parte mide $M-1$.
Si es extrema, use el reparto correspondiente.
Si es interior, use allí la lista de capacidad $M-u$ del primer reparto.
Quedan libres los sitios previstos para $u$ en el extremo inicial.
En ambos criterios las parejas y unidades pendientes caben por §1.

Se obtiene $B_r$ con los dos extremos prescritos.
En la arista de $p,r$ sobre $y$, la pared de $p$ tiene longitud $n-m(P)$.
Si $u>0$ no supera $n-u$, valor alcanzado por $B_r$.
La otra arista nueva se trata igual.
Para una arista con masa cero no se necesita igualdad.
La de $p,q$ estaba resuelta por §3.
Se aplica Cubo, dilatando previamente el núcleo y las tres paredes por el peso común.
Las esquinas deficientes siguen cubiertas en esa dilatación.
Así se obtiene el certificado puro. $\square$

**Consecuencias sin control de umbral.**

- Si los privados de $r$ miden hasta dos basta la elección de nombres.
- Si para cada centro sus privados miden hasta dos, siempre hay tal elección.
  Tome $pq$ con máxima cantidad de puntos del núcleo entre las tres rectas comunes.
  Si hay privados mayores entre esos centros, elija $p$ con uno máximo.
- Si $u=v=0$, alcanza que los privados retenidos sumen hasta $M$.
  En particular sirve un único privado largo que no supere $M$.

**Ejemplo.**
Para cualquier $m\ge3$ use $d=2m,\ u=v=m$.
Dé a $p$ y a $q$ dos rayos privados de tamaño $m^2+m$ a cada uno.
Dé a $r$ otros $2m$ rayos privados de tamaño $m$.
Use conjuntos disjuntos de puntos del núcleo para todas las rectas indicadas.
Todas las parejas que aún no pertenecen a una recta determinan rectas ordinarias.
Esto define la geometría porque las rectas indicadas se cortan a lo sumo una vez.
El primer criterio deja capacidad $m^2$ en cada extremo.
Así sirve para cualquier tamaño de esta familia, sin limitar los tres pesos.

## 5. Controles

**Parte deductiva asistida por cómputo.**
El [programa](control_primer_piso_en_grupos.py) comprueba las tres extensiones aritméticas de §3.
Véase el [registro](primer_piso_en_grupos.log).
Se probaron 30 casos para TP, (14).
Para TP, (16), se comprobaron 382500 extremos con repeticiones.
Se compararon signos y cuadrados con enteros exactos como en TP, §9.
Finalmente hubo 9487 casos de $J=4,5$ con $E<200$.
En 50 de ellos la cota $\delta_*$ fue positiva y se verificó TP, (12).
Además se usan las referencias con las verificaciones indicadas en ellas.

**Datos ilustrativos.**
Para $3\le n\le9$ se enumeraron todos los ideales planos de grado hasta $n-2$.
Se probaron todas las composiciones del primer piso.
Se recorrieron todas las listas de rayos salvo permutaciones, con al menos dos rayos.
También se recorrieron las elecciones opcionales de los dos extremos.
En 52360 consultas coincidieron la búsqueda directa de paredes y el criterio de capacidades.
Hubo 23788 consultas afirmativas.
No se exigió realización geométrica de las listas.
