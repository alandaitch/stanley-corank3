# Dos guardas a distancia tres en un ciclo alternante

**Teorema.** Supongamos que los dos emparejamientos verticales forman un solo ciclo.
Las dos clases mayores $M,N$ están a distancia tres en ese ciclo.
La pila admite las dos paredes para cualquier elección de pesos.
Su primera clase puede elegirse como la mayor debajo de ambas guardas.
El emparejamiento horizontal debe separar $M,N$ para aplicar la pila cúbica.
Los [criterios de las tres paredes](../raiz/PILA_DE_TRES_PAREDES.md) completan el certificado.

Rompamos los dos arcos abiertos entre $M$ y $N$.
Uno contiene dos puntos, llamados cortos.
El otro contiene $2h$ puntos, llamados largos.
Escribamos $T$ para el mayor peso corto y $f$ para un máximo entre todos ellos.
Las guardas pesan al menos $w_f$. Fijamos un desempate global.

## Una condición por parejas de puntos largos

Sea $a_1,\ldots,a_{2h}$ el arco largo en cualquier orientación.
Basta que cada pareja $(a_{2i},a_{2i+1})$, $1\le i<h$, tenga un peso hasta $T$.
Demostraremos primero esta afirmación.

Orientemos el arco corto desde su extremo menor hacia el extremo de peso $T$.
Orientemos el largo desde la guarda opuesta.
Las primeras aristas respectivas tienen colores distintos.
Para cada color, usemos como margen su guarda inicial.

Conservemos cortes de la forma $K+x+g_1$, $K+y+g_2$.
Aquí $K$ contiene un número par de puntos bajos, $x,y$ son los punteros.
Al comienzo $K$ está vacío y los punteros son los inicios de ambos caminos.
Tomemos como prefijo impar $K+F$, donde $F$ es el máximo bajo fuera de $K$.
Los cortes dominan ese prefijo, porque cada guarda domina a $F$.
Los cortes lo superan dentro de su margen, porque cada puntero es menor o igual que $F$.

Avancemos simultáneamente un sitio en ambos caminos.
Cada color añade la pareja del puntero opuesto y su siguiente vecino.
La nueva intersección incorpora los dos punteros.
El puntero corto pasa a ser el extremo de peso $T$.
Mantengámoslo fijo.
Avancemos de a dos sitios por el camino largo.
En tal avance, los dos sitios incorporados a $K$ son $a_{2i},a_{2i+1}$.
Un color añade la arista entre ellos y conserva el puntero corto.
El otro añade $a_{2i+1}a_{2i+2}$ y avanza su puntero largo.
Los dos cortes crecen exactamente por aristas del color correspondiente.
Al final permanecen dos punteros y cada corte omite una arista.

Los prefijos impares $K+F$ crecen de dos en dos.
Si el antiguo $F$ se incorpora a $K$, lo reemplaza el nuevo máximo exterior.
Entre esos dos prefijos agreguemos primero un sitio de menor peso.
Ese peso no supera ninguno de los dos punteros anteriores.
En efecto, los sitios incorporados a $K$ incluyen uno de peso hasta el menor puntero.
Para el movimiento simultáneo, contienen ambos punteros.
Para el movimiento doble esto sigue de la hipótesis sobre $T$.
Si ese sitio ya fuese $F$, ambos punteros tendrían su peso máximo.
Cualquier nuevo sitio tendría entonces peso suficiente, en el sentido de la cota superior.
El prefijo par cabe por tanto en ambos cortes.
En el último nivel se agrega el menor de los dos punteros restantes.
Se obtienen todas las ventanas. Esto prueba también el caso con $f$ corto.

## Barrido desde $f$ en el arco largo

Supongamos $f$ largo y empecemos por la cadena impar $K=(f)$.
Los cortes iniciales y sucesivos son $K+x,K+y$, para sus dos vecinos exteriores.
Ambos son uniones de aristas de sus colores.
Podemos agrandar $K$ por un punto a cada lado. Agregamos primero el menor.
También podemos agrandarlo en dos puntos por un solo lado.
Este paso vale si el menor de ambos puntos no supera ambos vecinos anteriores.
Pongamos primero ese menor en el orden de eliminación.
El prefijo par queda dominado por ambos cortes.
La nueva cadena impar contiene los anteriores cortes salvo el vecino del lado congelado.
Ese vecino permanece presente en el nuevo corte del mismo color.
Por tanto los cortes siguen anidados.
No incluimos ninguna guarda en $K$.

Sean $u,v$ las cantidades largas que quedan a izquierda y derecha de $K$.
Su suma es impar.
Si $|u-v|\ge3$, hagamos avances simétricos hasta agotar uno de los lados.
Mantengamos la guarda expuesta y avancemos de a dos por el lado restante.
Tal guarda pesa al menos todo sitio agregado.
Al quedar tres puntos largos, todos están del mismo lado.
El control finito descrito abajo completa ambos colores.
Su primera frontera también fija el margen correcto si ya se expuso $M$.

Consideremos ahora $|u-v|=1$ y $u+v>3$.
Si podemos consumir dos puntos en el lado corto, la diferencia crece hasta tres.
Lo anterior termina la construcción.
Si el movimiento falla, los dos próximos pesos cortos de ese lado superan al vecino opuesto.
Aquí “lado corto” se refiere a la cantidad larga pendiente en esa dirección.
En consecuencia, podemos consumir dos en el lado más largo.
A su vez, el avance simétrico siempre funciona.
Estos dos movimientos alcanzan las dos divisiones centradas en la capa siguiente.

Supongamos que nunca se alcanza una división con diferencia tres.
Asimismo, supongamos que fracasan ambas terminaciones con tres puntos restantes.
Entonces todos los pesos largos, salvo $f$, son menores que el máximo corto $T$.
Verifiquémoslo.

En las divisiones finales $1,2$ y $2,1$, el cálculo exige que ambos cortos
sean mayores que cada uno de los tres largos residuales.
Así, los cuatro largos extremos están bajo $T$ si ambas divisiones existen.
En una capa anterior, consideremos las uniones de conjuntos pendientes
para las dos divisiones $(t,t+1)$ y $(t+1,t)$.
Esta unión contiene los primeros y últimos $t+1$ puntos largos.
Al pasar a la siguiente capa, pierde un extremo de cada uno de estos dos segmentos.
Cada punto perdido fue el vecino del lado más largo de su propia división.
Por el fallo del movimiento sobre el lado corto, ambos vecinos cortos lo superaban.
Esos vecinos pertenecen a la unión de conjuntos pendientes en la siguiente capa.
Por inducción inversa, todos los puntos de cada unión están bajo $T$.
En la capa inicial sólo hace falta su única división.
La misma comparación domina el eventual sitio perdido al pasar a la primera capa doble.
Esto cubre cada punto largo salvo $f$. Con tres pendientes desde el inicio basta el control finito.
Si el arco largo sólo contiene dos puntos, se aplica directamente la primera construcción sin parejas interiores.

Por tanto, cada pareja interior contiene un peso hasta $T$.
La condición de la sección anterior permite recomenzar desde $f$ y concluir. $\square$

## Cálculo finito de la cola

Colapsemos $K$ a una ficha de masa cero.
Cada color debe empezar con la arista que incidía en esa ficha.
Su contribución exterior consiste en el único vecino del color correspondiente.
Hay cinco puntos bajos restantes y las dos guardas.
El ciclo auxiliar tiene ocho sitios incluyendo la ficha.
Como $K$ era impar, al reemplazarlo se mantiene la alternancia.
Los cortes inferiores se obtienen ordenando las otras tres aristas de cada color.
Basta revisar seis órdenes por pared, ambos márgenes y las permutaciones de cinco pesos bajos.
Para un prefijo residual $R$, se pide $R\preceq s\preceq R+g$.
La relación $\preceq$ compara la cantidad de clases por encima de cada peso.
Usamos también el prefijo vacío.
Ya está seleccionado el punto de $K$ necesario para que corresponda a una fila verdadera.
Las dos guías coinciden con los cortes previos por construcción.
La terminación conserva la última arista omitida y la pureza de la pila.

En 120 órdenes por distribución de los largos, las distribuciones $0,3$ y $3,0$ siempre funcionan.
Para cada distribución $1,2$ y $2,1$ quedan seis órdenes.
En todos, las dos posiciones cortas pesan más que las demás.
Los empates siguen por especialización de cualquier orden débil refinado.

[Enumeración directa](sonda_cola_ciclo.py) · [Registro](sonda_cola_ciclo.log)
