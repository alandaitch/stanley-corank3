# Contacto entre rayos con varias partes largas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Damos un criterio de contacto sin reserva de borde para una cadena sobre rayos de una geometría de rango tres, con pesos enteros positivos arbitrarios sujetos a las desigualdades del §2.
Permite que varias partes de la lista anterior superen el ancho del paso.
Se colocan al final y quedan fuera de la zona de contacto.
El criterio sirve con una base que cumpla una sola condición de proyección.
También puede usarse directamente en el tablero de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).

**Aplicación candidata a mano.**
En cualquier plano proyectivo de orden $q>2a+2$, con $a\ge4$, hay una familia con $a$ rayos de pesos heterogéneos y los demás rayos unitarios para la que se cumplen las siguientes afirmaciones.

- El dual de la expansión admite un certificado de Stanley.
- No hay pila real anidada en un eje para ninguna elección del orden de los puntos ni de los rayos.
- Las condiciones suficientes del §1 de [Rayos pesados](RAYOS_PESADOS.md) fallan para cualquier cruce y orden de rayos.

El ejemplo se da en el §4 y permite una cantidad arbitraria de rayos pesados.
La obstrucción adapta la de [Dos rectas pesadas](DOS_RECTAS_PESADAS.md).
El certificado usa la base de [Rayos pesados](RAYOS_PESADOS.md), §§2–4.

## 2. Criterio de contacto

Fije un punto $o$ de peso $c$.
Los rayos son las rectas por $o$ quitando $o$.
Ordene una lista de rayos $R_1,\ldots,R_a$, dejando los demás para la base.
Llamamos posteriores a $R_i$ tanto los rayos $R_j$ con $j>i$ como los de la base.
Denote por $G_i$ la masa de todos los rayos posteriores, sin $o$.
Suponga que queda rango tres al llegar a la base, que incluye $o$.
Escriba $w$ para la masa.

Ordene los puntos de cada $R_i$.
Borre los puntos en ese orden, rayo tras rayo.
Para un punto $u$ de $R_i$ forme la lista $A_u$ de masas de las rectas por $u$ que evitan $o$, restringidas a los rayos posteriores.
Solo se cuentan partes positivas.
Elija un orden para la lista.
Su suma es $G_i$.
Anexe como última parte el peso $c$ más la masa aún presente en el mismo rayo después de borrar $u$.
Así se tienen las masas de las clases reales en el paso de $u$.

Para una lista de suma $W$ use la escalera en $xy$ formada por los rectángulos con anchos $W-s,s$ para las sumas $s$ de prefijos propios no vacíos.
Esas sumas se llaman cortes.
Pida que la base tenga un certificado puro cuya proyección en $xy$ esté contenida en la escalera del último paso.

**Proposición candidata a mano.**
Para obtener el certificado de Stanley del dual de toda la expansión basta elegir los órdenes de las listas de modo que se cumpla uno de los siguientes permisos en cada par consecutivo $u,v$ de centros.
Ponga $C=w(v)$.

1. Las listas $A_u,A_v$ coinciden, en el mismo orden.
2. Todas las partes de $A_u$ son a lo sumo $C+1$.
3. Se pasa de $R_i$ a $R_{i+1}$.
   En $A_u$ ponga primero la parte de la recta $uv$, de masa $C+d$.
   En $A_v$ ponga primero una parte de masa al menos $d$.
   En el resto de $A_u$ ponga primero las partes de masa a lo sumo $C+1$ y después las de masa mayor.
   Exija que la suma de estas últimas, sin la parte inicial, sea a lo sumo $w(R_{i+1})$.

En el tercer permiso siempre hay una parte inicial posible en $A_v$.
Si $d>0$, la recta $uv$ aporta allí una parte de masa $d$.
Si $d=0$, sirve cualquiera.
Deben respetarse simultáneamente los órdenes que pidan los dos contactos de una misma lista.

**Prueba.**
Por [Cadena de dos rectas](CADENA_DE_DOS_RECTAS.md), §2, para cada corte $s$ de la lista completa de $v$ basta encontrar un corte de la de $u$ en $[s,s+C]$.
Todos los cortes son prefijos de las listas $A$, incluido el total de esa sublista.
Si las sublistas coinciden, sirve el mismo corte.
En el segundo permiso use el primer corte de $u$ que alcance $s$.
Existe porque la suma de $A_u$ es al menos la de $A_v$.
El prefijo anterior, admitiendo cero, terminaba a lo sumo en $s-1$.
Se llega por tanto a lo sumo a $s+C$.

En el tercer permiso, si $s\le C+d$, sirve $C+d$ porque $s\ge d$.
Si $s>C+d$, las sumas hasta el fin de las partes cortas alcanzan al menos
$$
                   G_i-w(R_{i+1})=G_{i+1}\ge s.
$$
Sirve de nuevo el primer corte que alcance $s$.
Esto da todos los anidamientos.
La proyección de la base permite iniciar la reconstrucción en orden inverso y la referencia prueba el resultado.

La cota $C+1$ puede sustituirse en cualquiera de los dos permisos por $C+g$ si todas las partes de $A_u,A_v$ son múltiplos de $g$.
En efecto, el prefijo anterior a $s$ termina entonces a lo sumo en $s-g$.

## 3. Versión por marcas

Se pueden ordenar todos los rayos y aplicar los mismos permisos a las columnas de todos menos el último, sin proporcionar una base adicional.
En esta variante $G_i$ suma las masas de los rayos siguientes del orden completo.
La construcción sirve para cualquier peso positivo de $o$.

Use el tablero inferior de Marcas.
En el bloque de columnas del rayo $R_i$ la altura es $G_i$ y el ancho $w(R_i)$.
Esto corresponde a tomar los prefijos de rayos como anchos en la escalera.
Divida ese ancho en las sucesivas masas de sus puntos.
En la columna de ancho $w(u)$ corte la altura según $A_u$, de abajo hacia arriba.
Marque la esquina superior derecha de cada rectángulo.

Por el §2, en cada contacto entre columnas $u,v$ todo extremo de segmento de $A_v$ de altura $s$ tiene en $A_u$ un extremo en $[s,s+w(v)]$.
Así la suma de las coordenadas de la marca asignada a una celda no decrece al pasar a la celda de la derecha.
En efecto, la columna $v$ termina $w(v)$ lugares más a la derecha.
Al subir, la misma monotonía es inmediata.
Luego en cada rectángulo la esquina marcada propia minimiza la distancia entre las marcas alcanzables.
Su perfil de edades es $[w(u)][z]$ para una parte de altura $z$, con $[k]=1+t+\cdots+t^{k-1}$.

Cada recta que evita $o$ toca una vez cada rayo que encuentra.
Lea sus pesos $a_1,\ldots,a_n$ en orden de rayos.
La contribución de la recta es
$$
              \sum_{i=1}^{n-1}[a_i]\left[\sum_{j>i}a_j\right]
               =\frac{n-1-\sum_i t^{a_i}+t^{\sum_i a_i}}{(1-t)^2}.
$$
La igualdad se obtiene por telescopado.
Es el perfil de rango dos invertido que pide (2) de Marcas.
Si la eliminación de $o$ deja rango dos basta el producto por la cadena de peso $c$.
En otro caso se aplica la proposición de esa referencia.

## 4. Pesos en el plano

Tome $a\ge4$, $q>2a+2$ y $b=q+1-a$.
En un plano proyectivo de orden $q$ elija $o$ y $a$ rayos $R_i$ por $o$.
Los otros $b$ rayos tienen todos sus puntos de peso uno.
Llame livianos a esos $qb$ puntos.
Los puntos de los $R_i$ y el propio $o$ son los pesados.

Ponga $r=\lfloor q/2\rfloor$, $Z=b+2$ y defina de atrás hacia delante
$$
                 D_i=Z+\sum_{j>i} M_j,\qquad M_i=(r-1)D_i .
$$
Cada $R_i$ tiene un punto distinguido de peso base $M_i$ y otros $r-1$ de peso base $M_i-1$.
Dé peso base $D_i$ a los $q-r$ restantes.
El peso base de $o$ es uno.
Numere los pesados en cualquier orden por índices $k=0,\ldots,aq$.
Para un pesado de peso base $h$ e índice $k$ el peso definitivo es
$$
                   T(Vh+2^k),\qquad T=q^2+1,\quad V=2^{aq+2}.           \tag{1}
$$
Todas las sumas de subconjuntos de pesados son distintas por reducción módulo $V$ después de dividir por $T$.
La suma de las potencias de dos es menor que $V/2$.

## 5. Certificado

Borre los rayos $R_i$ por el §2.
Cada rayo tiene $q$ puntos.
Empiece por el distinguido y continúe en cualquier orden.
Cada $A_u$ para $u\in R_i$ consta de $q$ partes, pues cada recta por $u$ que evita $o$ tiene exactamente un punto de cada rayo posterior.
Cada parte tiene masa menor que
$$
                 b+TV\sum_{j>i} M_j+TV/2 < TV D_i .
$$
Como todo punto de $R_i$ pesa al menos $TV D_i$, se cumple el segundo permiso en todos los pasos internos.
En particular las listas primera y última de un rayo se pueden ordenar independientemente.

Al entrar en $R_i$ desde el anterior, sea $v$ su punto distinguido.
Ponga primero en la lista anterior la parte con $v$ y use el tercer permiso.
Las demás partes se corresponden con los otros puntos de $R_i$.
Las de los $q-r$ puntos de peso base $D_i$ tienen masa menor que $TV(2D_i+1/2)<w(v)$.
Entre las $r-1$ restantes, la suma de todas las partes largas es a lo sumo
$$
          \sum_{x\in F_i} w(x)+(r-1) TV D_i
              \le\sum_{x\in F_i} w(x)+w(v)\le w(R_i),
$$
donde $F_i$ son los $r-1$ puntos de peso base $M_i-1$.
Así se cumple el permiso.
Cuando $i<a$, las $r-1$ partes son largas, pues cada cola incluye al menos un pesado de un rayo posterior de peso mayor que $2TV$, y la diferencia de pesos entre $v$ y cualquier punto de $F_i$ es menor que $3TV/2$.
Para $i=a$ basta la cota superior y no se requiere que ninguna parte sea larga.

En el último rayo $A_u$ consta de $q$ partes iguales a $b$.
Queda como base el conjunto de los $b$ rayos unitarios con $o$ de peso $c$.
Tiene rango tres.
La construcción de [Rayos pesados](RAYOS_PESADOS.md), §§2–4 y cierre del §5, da su certificado con proyección en la escalera de la lista de $q$ partes $b$ seguidas de $c$.
En concreto se parte del ideal sin $o$ con las dos proyecciones de (1) de esa referencia.
Después de intercambiar $x,y$ se repone $o$ en $x$.
La nueva losa cabe por el corte $qb$ y la parte trasladada por los cortes $jb$ con $1\le j<q$.
Se cumplen así todas las condiciones del §2.

## 6. Comparación con el criterio anterior

Para cualquier otro cruce $o'$ toda recta por $o'$ que no sea $oo'$ encuentra al menos $a-1$ puntos pesados distintos de $o'$.
No hay entonces dos rayos unitarios, que se piden en [Rayos pesados](RAYOS_PESADOS.md), §1.

Para el cruce $o$ deben tratarse todos los $R_i$, aunque se permita tratar también algunos rayos unitarios.
Dos de los índices $1,2,3,4$ que sean consecutivos quedan ambos fuera de la primera posición.
Considere el primero de esos dos rayos que se trate.
Llame $M,N$ a sus dos mayores pesos reales y $D$ al parámetro de la condición 2 de la referencia, con el nuevo orden.
Si $M'$ es el máximo del otro rayo, $D\ge M'$.
Por (1) se tiene $0<M-N<2TV<M'$.
La primera alternativa falla y no todos los pesos del rayo pueden ser múltiplos de $D$.
Además $M_i=rM_{i+1}$ para los índices iniciales consecutivos.
Por tanto $M<(r+1)M'<(q-1)D$.
Falla también la segunda alternativa.
Esto compara condiciones suficientes, sin atribuir al criterio anterior una necesidad.

## 7. Imposibilidad de una pila real en un eje

Use las ventanas de [Dos rectas pesadas](DOS_RECTAS_PESADAS.md), §2.
Dos centros sucesivos $u,v$ exigen por cada corte $s$ del segundo un corte del primero en $[s,s+w(v)]$.

**Los dos primeros no pueden ser livianos.**
En ambos pasos hay $q+1$ clases y cada clase del segundo tiene masa al menos dos, incluso después de quitar el primer punto.
La clase hacia $o$ tiene un pesado y cada otra tiene $a$ pesados.
Las $q$ ventanas de ancho uno son disjuntas.
Por tanto se emparejan todos los cortes en su orden.
Incluya los extremos, cuyas diferencias son cero y uno.
Al restar prefijos, las masas de las clases emparejadas difieren a lo sumo en uno.

Una clase tiene a lo sumo $q$ livianos y $T>q+1$.
Las masas de sus pesados coinciden en cada pareja de clases.
Por (1) coinciden los propios conjuntos de pesados.
Elija dos de las $q$ clases con $a$ pesados.
Cada una determina una recta porque $a\ge2$.
Ambas pasarían por los dos centros, lo que contradice la unicidad de la recta.

**No se puede pasar de un pesado a un liviano.**
Considere el primer paso de ese tipo.
Se habría retirado a lo sumo un liviano, por el apartado anterior.
Ese paso debe ocurrir para completar la pila, pues el conjunto de los livianos salvo uno sigue teniendo rango tres.
En efecto quedan dos rayos unitarios con al menos dos puntos cada uno.

Los cortes de los dos pasos, reducidos módulo $T$, cuentan sus livianos porque $qb<T$.
Las ventanas del segundo paso no cruzan el módulo, pues sus prefijos contienen a lo sumo $qb-1$ livianos.

Si el centro pesado no es $o$, cada clase del primer paso tiene $b$ livianos o ninguno, con posible pérdida de uno en una única clase.
Los residuos de los cortes son de la forma $jb$ o $jb-1$.
En el centro liviano hay $q$ clases de $b-1$ livianos y una de $q-1$, con la misma posible pérdida de uno.
En particular todas son no vacías.
Ponga $k=a+2$.
El corte tras $k$ clases es propio.
Su cantidad de livianos está entre
$$
                   k(b-1)-1=kb-k-1
           \quad\text{y}\quad k(b-1)+q-b=kb-3.
$$
Como $b>k+1$, hasta su ventana de ancho uno queda estrictamente entre $(k-1)b$ y $kb-1$.
No hay corte del primer paso que sirva.

Si el centro pesado es $o$, los residuos anteriores son $jq$ o $jq-1$.
En el centro liviano el segundo corte tiene entre $2b-3=2q-2a-1$ y $q+b-2=2q-a-1$ livianos.
La ventana queda estrictamente entre $q$ y $2q-1$, de nuevo imposible.
Esto termina la prueba.

## 8. Control

El [programa](control_contacto_entre_rayos.py) produjo el [registro](contacto_entre_rayos.log).
Importa la base, la inserción y el cálculo del numerador de [este programa anterior](control_rayos_pesados.py).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_contacto_entre_rayos.py
~~~

Se probaron 24 geometrías de cuatro rayos de tres puntos cada uno, con algunas transversales de tres o cuatro puntos y completando por pares.
Con una semilla fija se eligieron los pesos y las transversales.
Se verificaron las ventanas y la igualdad del polinomio de edades del §3, calculando las distancias en 1.645.706 celdas en total.

Para los planos sobre los cuerpos de órdenes $11,13,17,19$ se usaron todos los valores de $a$ del §4.
Se tomó como cruce el punto vertical del infinito.
Los rayos pesados fueron las primeras $a$ verticales con índices de pesos en orden de abscisa y luego ordenada creciente.
En los doce casos se verificaron las ventanas, la proyección a cada paso y el grado común de los sitios finales.
El numerador calculado por secciones del ideal coincidió con el obtenido por las incidencias del plano.
También se comprobaron las desigualdades para los dos órdenes de cada par de índices consecutivos, la distinción de las listas de masas pesadas en los centros livianos y los residuos del §7.
Las pruebas no dependen de estos cálculos.
