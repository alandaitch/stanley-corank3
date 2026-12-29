# Redondeo con dos alturas iguales no enteras

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Conserve los supuestos de [Partes consecutivas](PARTES_CONSECUTIVAS.md),
incluida la partición de un solo peso. Suponga que los pesos son enteros
y exactamente dos sitios tienen altura no entera en el eje elegido $z$.

**Teorema candidato a mano.** Redondee todas las abscisas hacia arriba,
todas las ordenadas hacia abajo y fije la altura por suma $n$ en cada sitio.
Se obtiene un certificado entero para los mismos pesos. También sirve
intercambiar los dos sentidos horizontales.

El ejemplo de [Dos semienteros](DOS_SEMIENTEROS.md) cumple las hipótesis.
Aquí puede haber más filas, y los caminos pueden usar otros pasos entre
los dos del segundo espesor partido.

## 2. Las dos partes y los dos caminos de cada signo

Usamos la relación de Partes consecutivas, §§2–7.
Las partes $I=b_i$, $J=b_j$ del peso $a_x$ son no enteras y $j=i+1$.
La única altura no entera es la de los sitios nacidos en $j$ porque una
altura es la suma de espesores desde el nacimiento hasta el final.
Los dos nacidos en $j$ tienen por tanto esa misma altura.

Los negativos nacen en $j$ por Partes consecutivas, §3.
Hay a lo sumo dos. Por el §7 citado, al menos un positivo usa dos pasos de $j$.
Su destino $u$ contribuye al menos dos veces en $U_{ju}=M$.
Así $M=n_*=2$. Los dos positivos tienen destinos distintos $u,v$.
Los dos nacidos en $j$ son negativos.

Identificamos un conjunto de etiquetas con su vector indicador o con su masa,
según el contexto. Escribimos la relación como
$$
                         I+P=J+R.
$$
Aquí $P$ es el conjunto no vacío de etiquetas positivas anteriores a $i$.
No hay negativas antes de $i$. Después de $j$ solo puede haber signos
negativos o ceros por $0\le U_{jk}=-2\rho_k$.
El conjunto $R$ de negativas posteriores incluye $u,v$.
Las dos duraciones negativas contienen todas las filas de $R$.
Las partes anteriores de los positivos son exactamente $P$.

Para cada comparación de coeficientes empleamos como variables independientes
$J$ y las etiquetas salvo $i,j$. Sustituimos $I=J+R-P$.
En efecto $a_x=2J+R-P$.
Las identidades de caminos y de filas valen como formas por Partes consecutivas.
También se comparan formas en tramos parciales de una fila.
Para justificar esto, cada hueco como vector de destino más pasos posteriores
tiene entradas de módulo a lo sumo $h+2$. Una coordenada de esquina se obtiene
sumando a lo sumo $h+1$ huecos y restando a lo sumo $h$ edades, con la
masa previa cuando corresponda. Las identidades usadas en un tramo comparan
dos coordenadas, la suma de sus huecos, la de sus edades y una masa previa.
Al escribirlas sobre las etiquetas, despejar $I,J$ sobre los pesos y duplicar,
los módulos de los coeficientes quedan por debajo de
$100(h+2)^2<m!(h+1)^m$. Basta la exclusión de relaciones cortas.
Aquí $m\ge9$ porque $K\ge5$ y hay al menos cuatro exteriores.

## 3. Los dos tramos que cambian

En la fila $j$, entre dos esquinas heredadas consecutivas o auxiliares,
la suma de huecos es $I+Q$, donde
$$
                    Q=M_i-X_{\rm izq}-Y_{\rm der}.
$$
En efecto las esquinas interiores son nuevas. Las coordenadas de los extremos
vienen de la fila $i$ y solo usan etiquetas anteriores a $i$.

Los caminos neutros con paso de $j$ deben tener también un paso de $i$.
En efecto sus fuentes contienen ambas etiquetas, pues las únicas duraciones
que empiezan en $j$ son negativas. Un destino $x$ no permitiría el paso.
El orden es primero $j$ y después $i$ por Partes consecutivas, §3.
El hueco neutro de $j$ lleva una copia de $I$ y ninguna de $J$.
En cada positivo el primer paso de $j$ deja una copia de $J$ y el segundo
ninguna, siempre sin $I$. Ambos huecos de cada positivo contienen su destino
y, salvo $J$, solo etiquetas posteriores a $j$. Los negativos no usan $j$.

Comparando el coeficiente de $J$ en $I+Q$, hay en cada tramo exactamente
un hueco con $I$ o $J$. Si lleva $I$, no puede haber ninguna etiqueta posterior
en el tramo. Por tanto es el único hueco y su vector es $I+Q$. En su camino
el paso de $i$ sigue inmediatamente al de $j$, porque un paso anterior en
índice no podría contener $I$ en su hueco.

Si el hueco lleva $J$, se tiene $Q=P$ y las etiquetas posteriores en el tramo
particionan $R$. Son dos tramos así. En cada uno solo puede estar el segundo
hueco del positivo contrario, pues no se puede repetir el destino.
Hay dos segundos huecos y por tanto uno en cada tramo.

Llame $A,B$ a los conjuntos de etiquetas de los segundos huecos positivos,
con $u\in A$, $v\in B$. El primer hueco de cada positivo contiene el segundo.
Así $A,B$ son disjuntos. Defina $D=R\setminus(A\cup B)$.
Los dos tramos son los siguientes, sin especificar el orden interno.

| Nueva esquina | Dos huecos |
|---|---|
| $N_A$ | $A$ y $J+B+D$ |
| $N_B$ | $B$ y $J+A+D$ |

El positivo de destino $u$ se llamará positivo de $A$ y el de $v$ positivo de $B$.
El de $A$ usa entre sus dos pasos de $j$ exactamente las etiquetas de $D$,
pues sus huecos sucesivos en $j$ son $J+A+D$ y $A$.
El mismo conjunto $D$ aparece en el otro positivo.

**No desaparecen esquinas al pasar de $i$ a $j$.**
Toda esquina nacida en $i$ sobrevive. Por el §5 citado hay al menos tantas
duraciones que terminan en $x$ como nacimientos en $i$. Para ese destino
un camino no puede tener pasos anteriores a $i$, pues su hueco contendría
$i$. Por tanto esas duraciones nacen en $i$ y contienen $j$.

Los dos huecos de $i$ procedentes de los negativos son $P,P$.
Los demás son neutros. Si el camino usa $j$, su hueco de $i$ es el $Q$
del tramo neutro anterior. Si no usa $j$, su fuente es una duración
que acaba en $i$. En efecto el destino no es $x$, y una fuente con $i$
pero sin $j$ es necesariamente tal duración. Su hueco de $i$ es la edad
de la esquina en $i$, pues todos los pasos de menor índice deben seguir
al paso de $i$. Recíprocamente cada duración que acaba en $i$ es neutra,
ya que ambos positivos contienen $j$ y los negativos nacen en $j$.
Debe usar el paso de $i$ y aporta su edad.

Así la lista de los $Q$ más las edades de las desaparecidas coincide
con la lista de huecos de $i$. Geométricamente eliminar una esquina de edad
$e$ fusiona sus dos huecos vecinos $g,h$ en $g+h-e$.
Conservando $e$ en una lista aparte, la suma de cuadrados aumentaría en
$2(g-e)(h-e)>0$. Cada fusión mantiene las desigualdades estrictas en los
otros extremos, pues el nuevo hueco supera a ambos. Al terminar quedarían
los $Q$ y las edades conservadas. La igualdad de listas impide la primera fusión.

## 4. Los pasos entre los dos de $j$

Para $k>j$ denote por $N_+(k),N_-(k)$ las cantidades de fuentes positivas
y negativas que contienen $k$. Por (2) y (3) de Partes consecutivas
$$
              t_k=-N_+(k)+N_-(k)+2\rho_k.
$$
En efecto $U_{ik}=0$ y $U_{ki}=1+H_{ik}+t_k$.
Para $k\in R$ resulta $t_k=-N_+(k)$ porque ambas negativas contienen $R$.
Luego para $k<l$ en $R$ se cumple $U_{kl}=N_+(k)$.

Cada positivo lleva en destino más pasos exactamente $1+S_k$ copias de $k\in R$,
con $S_k$ su indicador en la fuente. Si $k\in A\cup B$, entre los dos positivos
hay exactamente una copia desde el primer paso de $j$ en adelante.
Las otras $1+N_+(k)$ copias ocurren como pasos antes del primer $j$.
Si existiera $l\in D$ posterior a $k$, todos esos pasos tendrían $l$ en su hueco,
contra $U_{kl}=N_+(k)$. Por tanto $D$ precede a $A\cup B$.

Si $k<l$ están en $D$, hay $N_+(k)$ pasos de $k$ antes del primer $j$.
Ya agotan $U_{kl}$, de modo que entre los dos $j$ se usa $l$ antes de $k$.
Además, para $k\in D$ los $2+N_+(k)$ pasos positivos de $k$ llevan su destino.
Así $2+N_+(k)\le U_{ku}+U_{kv}=2N_+(k)$.
Se tiene $N_+(k)=2$. En esa fila cada positivo da dos huecos,
uno antes del primer $j$ y otro entre los dos $j$.
El primero lleva dos copias de $J$ y el segundo una.
Para el positivo de $A$, el segundo es
$$
                 J+A+D_{<k},\qquad D_{<k}=\{l\in D:l<k\}.
$$
Análogamente para $B$. Se agotan todas las copias de $u,v$
en esos cuatro huecos, antes de sustituir $I=J+R-P$.

Para $k>j$ fuera de $R$, los únicos huecos no enteros posibles son de los
negativos activos. En efecto, en un neutro los pasos de $j,i$ son consecutivos,
o no hay tal pareja. Los únicos pasos positivos que pueden dejar un solo $J$
son los de $D$. En cada negativo activo hay un paso de $k$ que precede al de $i$.
Los pasos de índices mayores que $j$ de ese camino son precisamente las
etiquetas fuera de $R$ de su duración y se usan en orden decreciente,
pues $U_{kl}=0$ para $l>k$ fuera de $R$. Su hueco en $k$ es
$$
                    I+P+\sum_{j<l<k,\ l\notin R} b_l .
$$
En particular los dos huecos coinciden cuando hay dos negativos activos.

## 5. Orientaciones de los huecos no enteros

En la fila $j$, para cada nueva esquina, la abscisa es la del extremo
izquierdo más el primer hueco de su tramo. La ordenada es la del extremo
derecho más el segundo hueco. Por tanto una sola de sus coordenadas
horizontales es no entera. Llame signo $+$ a tener ordenada no entera,
y signo $-$ a tener abscisa no entera.

En una fila posterior, lea de izquierda a derecha las paridades de las
coordenadas en el orden
$$
             X_0,Y_1,X_1,Y_2,X_2,\ldots,Y_{l+1},
             \qquad X_0=Y_{l+1}=0,
$$
donde paridad distingue enteros y semienteros no enteros.
Al cruzar una esquina solo hay cambio en las negativas activas, por la
altura del sitio. Al cruzar un hueco solo cambia si el hueco es no entero.
En la fila de índice $\min(A\cup B)$ están activas las dos negativas
y no hay huecos no enteros. Por tanto sus signos son opuestos.
Conservan esos signos en toda su vida.

Consideremos el desplazamiento que aumenta en $t$ las abscisas no enteras
y disminuye en $t$ las ordenadas no enteras, con $0<t<1/2$.
Cada altura cambia para mantener la suma $n$.
En las negativas el incremento de altura es su signo por $t$.
Todas las demás alturas permanecen fijas. Los huecos de cualquier fila
posterior a $j$ que eran enteros quedan fijos. Un hueco no entero
cambia por $+t$ en una transición de entero a no entero y por $-t$
en la contraria, pues se resta $X_{l-1}+Y_l$ de la masa previa.

Para $k>j$ fuera de $R$ hay tantos huecos no enteros como negativas activas.
Los cambios en las esquinas y en los huecos se equilibran, porque la lectura
empieza y termina en paridad entera. Los cambios en los huecos consisten
entonces en un incremento igual al de la altura de cada negativa activa.
Si hay dos, sus huecos originales coinciden, así que se pueden asignar
como se necesite.

**En una fila $k\in D$ el hueco $J+A+D_{<k}$ cambia con el signo de $N_A$,
y el análogo de $B$ con el de $N_B$.**
Probamos primero la afirmación sobre la esquina situada a la izquierda,
llamándola $N_A$ por intercambio de nombres si hace falta.
Use los funcionales
$$
 \lambda=[J]-[u]-[v],\qquad \mu=[u]-[v]
$$
en las variables independientes tras sustituir $I=J+R-P$.
Ambos se anulan en $I+J$.
La masa previa y las edades distintas de las dos negativas tienen valores cero
para ambos, pues $u,v$ son posteriores a $k$ y los demás intervalos que usan
alguna de las dos partes deben llevar ambas.
Las dos clases de huecos positivos en la fila $k$ tienen valores

| Hueco | $\lambda$ | $\mu$ |
|---|---|---|
| antes del primer $j$ del positivo de $A$ | 1 | 1 |
| entre los dos $j$ del positivo de $A$ | 0 | 1 |
| antes del primer $j$ del positivo de $B$ | 1 | $-1$ |
| entre los dos $j$ del positivo de $B$ | 0 | $-1$ |

Todo otro hueco tiene ambos valores cero. En efecto ya se agotaron $u,v$
y en un neutro de esa fila aparecen ambas partes o ninguna.

Si $N_A$ tiene signo $+$, use el tramo desde el inicio de la fila hasta ella.
Su ordenada es una forma en etiquetas anteriores a $i$ más $J+B+D$.
La suma de huecos es la masa previa menos esa ordenada, más las edades
interiores del tramo. Da $\lambda=0$ y $\mu=1$.
Por la tabla contiene el hueco no entero de $A$ y ningún otro no entero.
Es una transición de entero a no entero y aumenta en $t$.

Si $N_A$ tiene signo $-$, su abscisa contiene $J+B+D$ y la ordenada
de $N_B$ contiene $J+A+D$, ambas con sumandos adicionales anteriores a $i$.
Entre ellas debe sobrevivir al menos una esquina nacida en $i$ o antes.
Si no, la suma de huecos del tramo, calculada como masa previa menos
esas dos coordenadas más las edades interiores, tendría coeficiente $-1$
sobre $b_k$. La masa previa lleva una copia por $I$, cada coordenada
lleva una copia por $D$ y las edades interiores no llevarían ninguna.
Pero todos los huecos tienen coeficiente no negativo en $b_k$,
también después de sustituir $I$.

Tome el tramo desde $N_A$ hasta una de esas esquinas antiguas.
La ordenada final solo usa etiquetas anteriores a $i$.
Al restar la abscisa inicial se obtiene de nuevo $\lambda=0$, $\mu=1$
para la suma de huecos. Ahora la única transición de hueco no entero
es de no entero a entero y el hueco de $A$ disminuye en $t$.
En ambos casos el otro hueco no entero tiene la variación contraria
por el equilibrio de las transiciones. Esto prueba la afirmación.

## 6. Reconstrucción de caminos

Escriba $A$ para el conjunto cuya esquina $N_A$ sube en altura,
$B$ para el de la que baja. Las filas $i,j$ son sustituidas por tres,
con espesores
$$
                         I-t,\quad 2t,\quad J-t .
$$
La fila $i$ conserva sus huecos. En la fila de espesor $2t$ se ha insertado
solo $N_A$. En la de espesor $J-t$ están ambas esquinas nuevas.
No hay otras variaciones de orden ni de dominación porque las diferencias
horizontales de distinto tipo eran al menos $1/2$ y cada tipo recibe
un desplazamiento común. Todas las esquinas de $i$ sobreviven por el §3.

En los tramos neutros de $j$ aparecen los huecos $I+Q-t$ e $I+Q+t$,
respectivamente en las filas de espesor $2t$ y $J-t$.
Para las otras dos parejas, sin indicar el orden horizontal, la cuenta es

| Tramo | Fila de espesor $2t$ | Fila de espesor $J-t$ |
|---|---|---|
| de $N_A$ | $A, J+B+D-t$ | $A+2t,J+B+D+t$ |
| de $N_B$ | $P+I-t$ | $B,J+A+D+t$ |

La tabla sale de restar las coordenadas desplazadas a las nuevas masas previas.
Ahora se conservan todos los extremos de los caminos con las modificaciones siguientes.

- En un neutro reemplace $J,I$ por $J-t,2t,I-t$.
- En cada negativo, los pasos posteriores en índice a $j$ tienen sus huecos
  desplazados como sus duraciones por el §5. El que sube usa después
  $2t,I-t$ y el que baja usa $I-t$. Los dos recuperan el hueco $P$.
- En el positivo de $A$, en lugar de $J$, los pasos de $D$ y $J$,
  use $J-t$, los mismos pasos de $D$, $J-t$ y $2t$.
  El primer hueco es $J+A+D+t$, en $D$ hay desplazamiento $+t$,
  y los últimos huecos son $A+2t,A$.
- En el positivo de $B$ use $J-t,2t$, los pasos de $D$ y $J-t$.
  Quedan $J+B+D+t,J+B+D-t$, los huecos de $D$ con desplazamiento $-t$
  y al final $B$.

Todos los demás pasos quedan iguales. Se agotaron los huecos y se mantuvieron
los destinos. Se conserva el numerador para cada $0<t<1/2$.
Al intercambiar los ejes se obtiene la otra dirección de desplazamiento.

Por continuidad del numerador por inclusión y exclusión vale la misma identidad
al llegar a $t=1/2$. Los sitios son entonces enteros no negativos, de suma $n$.
No puede aparecer una coordenada cero ni dos sitios iguales. En tal caso,
omitiendo las cajas vacías y duplicadas habría menos de $h$ sitios.
Cada caja restante aporta $-1$ al coeficiente en $n$ y ninguna intersección
de dos distintas puede alcanzarlo, contra el coeficiente $-h$.
Esto prueba el resultado. $\square$

## 7. Control

Ejecute `python3 control_redondeo_con_dos_alturas_iguales.py`.
Vea `redondeo_con_dos_alturas_iguales.log`.
Se ensayan pares de palabras positivas para $2\le |R|\le5$, con algunos
órdenes fijados fuera de los pasos de $D$, y se comprueban las consecuencias
del §4 en los casos que satisfacen las cotas de parejas.
También se verifican las dos orientaciones del §5 en las permutaciones
de los seis sucesos relevantes, con una separación antigua cuando se exige.
Por último se comprueban los cambios de caminos en 2800 listas de masas.
Estos controles locales no sustituyen la prueba ni exigen que los datos
de ensayo provengan de matroides.
