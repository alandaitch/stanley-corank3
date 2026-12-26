# Un paso por tres rectas que ninguna firma del ortante puede realizar

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado por estados

Fije $r_1,r_2,r_3\ge3$ y $m\ge0$ enteros.
Tome en rango tres una geometría simple cuyas únicas rectas largas sean tres rectas disjuntas de esos tamaños.
Fuera de ellas quedan $m$ puntos.
Todos los pesos iniciales son uno.
Complete con parejas ordinarias.
Agregue un punto $f$ sobre las tres rectas, con los demás rayos unitarios.
Esto sigue definiendo una geometría, pues dos rectas distintas se cortan a lo sumo en un punto.

**Teorema candidato a mano.**
Existe un certificado previo $G$ con las propiedades siguientes.

1. Se llega a $G$ con pasos tropicales cuyas firmas provienen de sectores monótonos de todo el ortante.
2. Se puede insertar $f$ mediante un paso tropical por las caras de $G$.
   Ningún paso desde $G$ para esa inserción puede usar una firma sobre las caras que sea restricción de sectores monótonos de todo el ortante.
   En particular falla [Relleno del trípode](RELLENO_DEL_TRIPODE.md) para todo sector global, incluso permitiendo relleno impuro y sin fijar centros.
3. Si $m\ge1$, el paso obtenido permite además inflar a todo peso positivo de $f$ por [Firmas por filas](FIRMAS_POR_FILAS.md).
4. Si $m=0$, para ningún peso de $f$ mayor que uno existe un certificado que contenga a $G$.
   En particular ningún paso de peso uno desde ese $G$ admite después el paso paralelo.

Se trabaja siempre con el certificado previo que se construye abajo.
No se excluyen otras trayectorias ni otros certificados de la misma geometría.

## 2. Tres ausencias mínimas

Ponga $D=r_1+r_2+r_3+m$ y $d=D-3$.
Use exponentes con índices $x,y,z$.
Defina los cuatro parámetros siguientes.

| Caso | $a$ | $b$ | $c$ | $\mu$ |
|---|---:|---:|---:|---:|
| $m\ge1$ | $r_2$ | $r_3$ | $r_1+m-1$ | $m-1$ |
| $m=0$ | $r_2-1$ | $r_3-1$ | $r_1$ | $1$ |

Escriba $S=a+b+c$.
En la primera fila $D=S+1$ y en la segunda $D=S+2$.
Tome los tres centros
$$
              \alpha=(a+1,b,\mu),\qquad
              \beta=(0,b+1,c),\qquad
              \gamma=(a,0,c+1).                                       \tag{1}
$$
Sus grados son $D-r_1,D-r_2,D-r_3$ respectivamente.
Los máximos coordenada a coordenada de dos centros tienen grado $S+2$.
En efecto, $\mu<c$ y los tres máximos son
$$
             (a+1,b+1,c),\quad(a+1,b,c+1),\quad(a,b+1,c+1).
$$
Sea $C$ el conjunto de todos los múltiplos de al menos un centro.
Los tres conos son disjuntos hasta el grado $D-1$ inclusive.

**Certificado inicial.**
Tome como $G$ todos los monomios hasta grado $d$ que no pertenezcan a $C$.
Es un ideal de orden y es puro.
Para verlo, un exterior de grado menor que $d$ tiene a lo sumo un sucesor inmediato en $C$.
Dos sucesores en el mismo cono pondrían también al punto en ese cono, por tomar su mínimo.
En conos distintos darían una intersección en grado a lo sumo $d+1$, por tomar su máximo.

Por la fórmula del numerador de [Abanicos](ABANICOS_FERRERS.md), §5, para pesos unitarios cada recta de tamaño $r$ exige, hasta grado $D-3$, el número de ausencias correspondiente a un cono de grado inicial $D-r$.
Las parejas no contribuyen y tampoco los términos de punto.
Por disjunción, $G$ tiene la serie pedida.

**Inserción de peso uno.**
Después de prolongar las tres rectas, cada exponente inicial $D-r_i$ se conserva.
Las demás rectas siguen siendo ordinarias.
Así el conjunto $J$ de todos los exteriores hasta grado $d+1$ es el certificado pedido para peso uno.
La misma prueba de pureza sirve porque $d+2=D-1$.
Hasta grado $d$ la serie no cambió.
Cualquier paso por caras debe contener a $G$ por divisibilidad de las imágenes.
Por tanto conserva todas las ausencias anteriores.
Los múltiplos de los centros agotan las ausencias también en grado $d+1$.
Así $J$ es el único certificado de peso uno que contiene a $G$.

## 3. Una firma en el simplex y el obstáculo global

En todas las posiciones de grado menor que $S$ use esta regla.

- Si $x\ge a$ e $y<b$, elija $x$.
- Si $y\ge b$ y $z<c$, elija $y$.
- Si $z\ge c$ y $x<a$, elija $z$.
- Si las tres coordenadas están por debajo de sus respectivos umbrales, elija $x$.

No pueden alcanzarse los tres umbrales a la vez.
Cuando se alcanza alguno hay un único cambio cíclico desde una coordenada que lo alcanza a otra que no.
Por eso la regla es una función.
Se conserva la etiqueta al subir por su eje o bajar por cualquiera de los otros, mientras se permanezca en la región indicada.
Para la última línea, subir por $x$ solo puede conservar esa línea o pasar a la primera.
En particular sobre cada capa vale la monotonía por conos.
En efecto, cada transferencia hacia el eje elegido puede hacerse bajando primero por el otro eje.

Ningún exterior entra en $C$ al subir por su eje.

- Al subir por $x$ se tiene $y<b$, así que no se alcanza $\alpha$.
  El cono de $\beta$ no depende de $x$.
  Si se pudiera entrar en el de $\gamma$, se tendría $x=a-1$ y $z\ge c+1$, que da color $z$.
- Al subir por $y$ se tiene $y\ge b$ y $z<c$.
  Lo primero impide entrar en el cono de $\alpha$, lo segundo impide entrar en el de $\beta$ y el de $\gamma$ no depende de $y$.
- Al subir por $z$ se tiene $z\ge c$ y $x<a$.
  Las cotas en $z$ de $\alpha,\beta$ ya se cumplen y el cono de $\gamma$ exige $x\ge a$.

Como $d<S$, tenemos una firma sobre las caras anteriores.
En [Firmas por filas](FIRMAS_POR_FILAS.md) se cumple la primera condición.
La segunda y la tercera son vacías porque todo exterior de grado a lo sumo $d$ está presente en $G$ y en $J$.
Queda probado el paso tropical.
Si $m\ge1$, también $d+1<S$.
La regla da las etiquetas de los máximos de $J$, cumple la cuarta condición por descenso y la quinta es vacía.
Así para peso $w\ge1$ se pueden usar los máximos
$$
                   t+(w-1)e_{i(t)},\qquad t\in J,\quad |t|=d+1,        \tag{2}
$$
donde $i(t)$ es la etiqueta recién definida.

**Ninguna firma global sirve.**
Considere el punto $q=(a,b,c)$, de grado $S$, en una partición monótona del ortante.
Ponga $\delta=S-d$, igual a dos para $m\ge1$ y a uno para $m=0$.
Su color impone el mismo color al punto de la segunda columna de la tabla, bajando solo por otro eje.

| Color de $q$ | Cara anterior obligada a ese color | Centro que divide su imagen |
|---|---|---|
| $x$ | $(a,b,c-\delta)$ | $\alpha$ |
| $y$ | $(a-\delta,b,c)$ | $\beta$ |
| $z$ | $(a,b-\delta,c)$ | $\gamma$ |

En ambos casos de la tabla del §2 estas caras tienen grado $d$, están por debajo de $q$ y son exteriores.
En la primera fila se usa $c-\delta\ge\mu$.
En todas las filas la imagen quedaría ausente en $J$.
Por el §2 esto impide cualquier paso con firma global.
El mismo argumento excluye todo relleno del trípode, pues su primera condición exige la presencia de todas las imágenes de $G$.

## 4. Cuando no queda ningún rayo unitario

Sea $m=0$ y $w\ge2$ el peso de $f$.
Hasta grado $D-1$ el número requerido de ausencias es exactamente el de los elementos de $C$.
En efecto, el numerador sigue teniendo los tres términos de recta en grados $D-r_i$ porque esas rectas tienen ahora masas $w+r_i$ y la masa total es $D+w$.
Las demás rectas son parejas de puntos antiguos y aportan términos desde $D+w-2\ge D$.
No hay pareja nueva por $f$.
Los términos de puntos tampoco aparecen antes de $D$.

Por tanto todo certificado que contuviera a $G$ conservaría sus ausencias hasta grado $d$.
Seguirían faltando todos los múltiplos de los tres centros, que agotan la cuenta hasta grado $D-1$ por disjunción.
En particular $q=(a,b,c)$ de grado $D-2$ tendría que pertenecer al certificado, pues no pertenece a $C$.
Pero sus tres sucesores inmediatos están en $C$.
El grado de pureza requerido es $D+w-3\ge D-1$.
Esto es imposible.
La conclusión no presupone que los pasos tengan firma, solo que se conserve el ideal anterior.

## 5. Llegada al estado previo

Queda demostrar que se puede llegar a $G$ por pasos tropicales desde una base.
Denote por $A,B,H$ las tres rectas de los tamaños indicados en ese orden.
Empiece por dos puntos de cada una y por los $m$ puntos exteriores, tomando primero una base.
En esta etapa todas las geometrías previas desde esa base son uniformes de rango tres.
Sus certificados son los simplex completos hasta el grado requerido.
Se puede pasar de uno a otro trasladando los máximos por $x$ y agregando las posiciones de grado superior con coordenada $x$ igual a cero.

Complete ahora $A$, después $B$ y por último $H$.
Cada paso prolonga únicamente la recta que se está completando.
Ponga
$$
                \alpha_0=\alpha-(r_2-2)e_x-(r_3-2)e_y,\qquad
                \beta_0=\beta-(r_3-2)e_y.
$$
Todas las coordenadas son no negativas.
Para describir los certificados en cada etapa se usan ausencias por conos hasta el grado superior vigente.
Un centro que corresponda todavía a una recta de dos puntos está un grado por encima del grado superior y no quita ningún monomio.

- Al completar $A$ use solo el centro $\alpha_0$.
  Elija $x$ si $x\ge(\alpha_0)_x$ y en otro caso $y$.
  Ningún exterior entra en el cono, pues el primer sector ya cumple la cota de $x$ y el segundo sigue por debajo.
- Al completar $B$, después de añadir $j$ puntos de esa recta, use $\alpha_0+j e_x$ y $\beta_0$.
  La firma es constante $x$.
  Las ausencias del primer cono se trasladan por $x$.
  El segundo cono es independiente de $x$.
- Al completar $H$, después de añadir $j$ puntos de esa recta, use
  $\alpha_0+(r_2-2)e_x+j e_y$, $\beta_0+j e_y$ y $\gamma$.
  La firma es constante $y$.
  Las ausencias de los dos primeros conos se trasladan por $y$.
  El tercer cono es independiente de $y$.

En cada etapa de masa $n$ los centros tienen grado $n$ menos la longitud de la recta correspondiente.
Los máximos de dos centros tienen grado al menos $n$.
En la etapa de $B$ el máximo es $(a+1-(r_2-2)+j,b+1-(r_3-2),c)$.
Su grado es $S+2-(r_2-2-j)-(r_3-2)$.
En la de $H$ se resta $r_3-2-j$ a cada grado de máximo del §2.
Por el mismo argumento de disjunción y pureza del §2 se obtienen los certificados de los prefijos.

En cada paso las imágenes de las caras antiguas están presentes en el nuevo certificado.
En las dos etapas de firma constante esto usa el traslado de los conos anteriores y la independencia del nuevo respecto del eje de traslado.
Toda imagen de una ausencia previa sigue ausente.
Por tanto las caras agregadas no son imágenes de ningún punto de la capa anterior.
Cumplen la regla de la recta porque una infracción produciría una preimagen al restar la dirección prohibida, por monotonía.
La cantidad de agregados es la pedida por diferencia de las series.
Todas las firmas de este apartado están definidas en el ortante completo.
Se termina con los centros de (1), es decir, con el certificado $G$.

## 6. Control

El [programa](control_separacion_del_ortante.py) produjo este [registro](separacion_del_ortante.log).
Se recorrieron las 135 combinaciones ordenadas de $3\le r_i\le5$ y $0\le m\le4$.
Se agregaron los casos $(r_1,r_2,r_3,m)=(7,4,3,0),(3,5,7,6)$.

En cada paso desde la base se verificaron las imágenes, la cantidad de agregados y las restricciones de los conos sobre las caras.
Al completar cada recta punto a punto y al insertar $f$ se comparó la serie por divisibilidad con el numerador calculado a partir de las incidencias.
Se comprobaron los tres conflictos en $q$.
Para $m\ge1$ se verificaron también las etiquetas de los máximos y las series para pesos dos y cuatro de $f$.
Para $m=0$ se comprobaron en esos pesos las cuentas de ausencias hasta grado $D-1$ y los sucesores prohibidos de $q$.

El caso $r_1=r_2=r_3=3$ y $m=0$ tiene 25 caras previas y 27 tras la inserción de peso uno.
Con un unitario adicional tiene 33 y 36, respectivamente.
Los controles no se usaron en la demostración.
