# Barridos sobre los dos emparejamientos verticales

Sean $B,C$ dos emparejamientos perfectos de las mismas clases exteriores.
Se admite que compartan aristas. Su unión es una colección de ciclos pares.
Una arista compartida cuenta como un ciclo de longitud dos.
Las dos clases mayores tienen pesos $M,N$, con $M\ge N$.
Queremos un orden de prefijos puntuales $P_j$ que reserve ambas clases.
Cada color $D$ requiere cortes internos $s$ con $P_j\le s\le P_j+d_D$.
Sus márgenes son $M,N$, intercambiables.

## Un ciclo que contiene ambas guardas

**Proposición.** Supongamos que las dos clases mayores pertenecen al mismo ciclo.
Su distancia cíclica debe ser par.
Entonces podemos empezar en cualquier otro punto de ese ciclo.
También podemos insertar cualquier número de ciclos restantes en el orden.
Si el punto inicial admite la pared horizontal, obtenemos un certificado cúbico.

Los dos arcos abiertos entre las guardas tienen longitud impar.
Sea $A$ el que contiene el primer punto $f$, y $D$ el otro.
Consideremos inicialmente la subcadena impar $K=(f)$ dentro de $A$.
Llamemos $l,r$ a los vecinos exteriores inmediatos de $K$.
Uno de $K+l,K+r$ es unión de aristas azules.
El otro es unión de aristas del segundo color.
Esto sigue recorriendo alternativamente las aristas de la subcadena.
Tales conjuntos serán los dos cortes de este nivel.
Difieren del prefijo impar $K$ en una sola clase.

Mientras ambos vecinos pertenezcan a $A$, agreguémoslos en orden creciente de peso.
Ambos cortes dominan el primer prefijo par, porque agregamos el menor.
Cada corte supera el prefijo impar a lo sumo en $N$.
Queda una cadena impar más larga. Ambas elecciones de corte son crecientes.
Si un vecino es una guarda, mantengámosla fuera del orden.
Avancemos dos sitios seguidos desde el lado opuesto.
Ambos existen, salvo que ya tengamos todo $A$.
En efecto, la cantidad restante dentro de $A$ es par.
El primer vecino agregado pesa a lo sumo la guarda congelada.
Los mismos dos cortes dominan el prefijo par.
En este avance los cortes del siguiente nivel retienen ambos cortes previos, color por color.
El color que alcanza la guarda permanece fijo al avanzar dos lugares.
Demos margen $M$ al color que llega a la guarda mayor cuando $K=A$.
Así, toda guarda encontrada anteriormente respeta el margen adjudicado.
Al completar $A$, los cortes son $A+N$ y $A+M$.

En $D$ empecemos por su punto central. Ambos cortes anteriores admiten ese prefijo.
Aumentemos la subcadena central impar $V$ de dos en dos.
Cada conjunto $V$ sin alguno de sus extremos consta de parejas consecutivas.
Sus dos elecciones corresponden precisamente a los dos colores.
Para cada color tomemos $A$ completo, su guarda y su elección de $V$ sin extremo.
Resultan cortes anidados de aristas verdaderas.
En el prefijo que contiene todo $V$, el corte reemplaza el extremo omitido por su guarda.
Por tanto domina todo ese prefijo.
Agreguemos cada pareja de extremos nuevos en orden decreciente de peso.
Para el prefijo anterior sólo faltaba el menor de esos extremos.
Restar cualquier extremo quita al menos ese peso.
Así el corte supera el prefijo anterior a lo sumo en la guarda.
Esto verifica las dos ventanas sucesivas de cada color.
El corte final de cada color omite una arista, luego sigue siendo propio.

Pueden insertarse ciclos adicionales en la frontera $K=A$.
En un ciclo libre de longitud $2s$ fijemos un vértice cualquiera.
Tomemos subcadenas impares concéntricas alrededor suyo, hasta longitud $2s-1$.
Para cada color usemos las parejas internas que cubren toda la subcadena excepto un extremo.
Antes de agregar su último extremo, incorporemos el mayor de ambos extremos.
Se repite exactamente el argumento anterior con ambas guardas reservadas.
Para cerrar el ciclo agreguemos su vértice restante.
El nuevo corte es todo el ciclo y la antigua guarda, además del prefijo fijo $A$.
La ventana superior de ese prefijo par alcanza el corte.
La transición precedente ya usó las parejas interiores de la última subcadena impar.
Tras cerrar este ciclo, su peso se suma por igual a todos los prefijos y cortes siguientes.
Esto permite repetir la inserción en la misma frontera. $\square$

Si el inicio exigido se encuentra en un ciclo libre, éste puede recorrerse primero.
Desde cualquier sitio se expanden cadenas impares concéntricas.
Como en el primer barrido, elegimos primero el menor vecino.
Los cortes son siempre la subcadena y uno de sus dos vecinos.
Cuando queda un único vértice, ambos cortes ya completan el ciclo.
Así regresan las dos fronteras al mismo peso para entrar al ciclo de las guardas.

La pared horizontal puede elegirse como en PILA_DE_TRES_PAREDES.md.
Alcanza que las dos mayores estén en partes distintas del emparejamiento restante.
Se toma como inicio el tercer punto por peso.
Los otros extremos y el primer orden de partes se eligen allí.
Las aristas simultáneas artificiales representan restricciones adicionales.
Al deshacerlas se conservan todos los cortes usados.

[Control autónomo](ciclo_guardas.py) · [Registro](ciclo_guardas.log)

## Guardas en componentes diferentes

**Proposición.** Si las guardas están en ciclos diferentes, puede empezarse en el ciclo de $N$.
También sirve un inicio en cualquier ciclo sin guardas.

En el ciclo de $N$, quitemos $N$ y llamemos $A$ al camino restante.
Tiene longitud impar. El barrido del primer arco funciona desde cualquier sitio de $A$.
Al llegar a una frontera, el vecino fijo es siempre $N$.
Cuando ya se seleccionó $A$, ambos colores pueden completar su ciclo agregando $N$.
Sin aumentar el prefijo puntual, conservemos esos cortes como reservas de margen $N$.
Los demás ciclos libres se insertan precisamente aquí, usando el argumento anterior.

En el ciclo de $M$, quitemos $M$. El resto forma otro camino impar $D$.
Recorrámoslo desde su centro, seleccionando extremos por parejas como antes.
Cada corte conserva el ciclo completo de $N$.
Agrega las parejas interiores de su subcadena, omitiendo el extremo correspondiente.
La diferencia reemplaza una sola clase por $N$, que domina a todo $D$.
Entre niveles agregamos el mayor extremo primero, como exige la comparación superior.
El margen $N$ ya alcanza en ambas paredes.
Su último corte omite la pareja del propio color que contiene a $M$.
Un inicio en una componente libre se resuelve completando esa componente primero.
Esto concluye la prueba. $\square$

## Guardas antípodas a distancia impar

**Proposición.** Si ambas guardas son antípodas, también se admite distancia impar.
Los demás ciclos pueden recorrerse completamente antes de entrar en su componente.
Si el tercer punto mayor pertenece al ciclo principal, hace falta situar los ciclos libres después.
La observación final explica ese caso.

Para la construcción local escribamos el ciclo como
$$N,a_1,\ldots,a_s,M,b_1,\ldots,b_s,$$
con $s$ par. Para $s=0$ no hay punto exterior bajo en esta componente.
Llamemos azul al color de $Na_1$ y rojo al de $Mb_1$.
Son colores distintos, por la paridad de $s$.

En el nivel $j$ tomemos $K_j=\{a_i,b_i: i<j\}$.
Los cortes son $K_j$ junto con la guarda propia y un puntero.
Los punteros son $a_j,b_j$ cuando $j$ es impar, en los colores azul y rojo.
Cuando $j$ es par se intercambian.
Al empezar obtenemos las aristas $Na_1,Mb_1$.
En cada transición un color agrega $a_ja_{j+1}$ y el otro $b_jb_{j+1}$.
Por la alternancia, siempre son aristas del color requerido.
Los cortes del último nivel siguen excluyendo una arista.

Construyamos los prefijos de puntos, dejando fuera las dos guardas.
En cada nivel el prefijo impar será $K_j+F_j$.
Aquí $F_j$ es un punto de peso máximo fuera de $K_j$ entre los puntos bajos.
En particular, se empieza por el punto de mayor peso debajo de $N$.
Los prefijos impares quedan anidados si, entre empates, se mantiene el máximo previo mientras sea posible.
Al empezar otro nivel, el nuevo conjunto $K$ incorpora los dos punteros anteriores.
Cuando ya contenía el máximo puntual previo, elijamos el siguiente; así nunca se pierde un punto.
El prefijo impar está por debajo del corte de ambos colores.
Cada corte lo excede a lo sumo en su guarda, porque sus punteros pesan a lo sumo $F_j$.

Entre dos prefijos impares hay dos puntos nuevos.
Tomemos primero el menor de esos dos.
Su peso no supera el menor de los punteros $a_j,b_j$.
En efecto, uno de los punteros menores está disponible, salvo que ya sea $F_j$.
En ese caso, ambos punteros tienen el máximo peso restante.
Cualquier sitio nuevo cumple entonces la desigualdad.
En el último nivel, se incorpora el único punto bajo todavía faltante.
También pesa como máximo el menor puntero: queda el menor de los dos.
Así el prefijo par queda bajo ambos cortes: reemplazar $F_j$ por la guarda sólo aumenta su peso.
La cota superior para la ventana par sigue de la ventana impar anterior.
La misma demostración vale bajo todos los umbrales de peso. $\square$

**Componentes libres.** Si el inicio global pertenece a una componente libre, recorrámosla en primer lugar.
Después podemos recorrer cualquier otra componente libre, antes de iniciar el ciclo principal.
Para un inicio principal, insertemos los ciclos libres junto al último nivel.
Allí falta sólo el menor de los dos punteros terminales.
Tras agregarlo, el prefijo $P$ contiene todos los puntos bajos del ciclo principal.
Los cortes de este nivel valen $P-e_i+g_i$ para las dos guardas $g_i$.
El punto omitido $e_i$ es uno de los dos punteros.
No afirmamos que esos márgenes permitan siempre insertar ciclos adicionales.
Por tanto, en este caso la proposición se aplica al ciclo principal aislado.
Si las partes horizontales admiten otro inicio en una componente libre, también sirve la concatenación anterior.
[Control de antípodas](antipodas.py) · [Registro](antipodas.log)

## Un ciclo principal sin primer punto prescrito

**Lema.** Si el ciclo contiene ambas guardas, admite todos sus pisos con ambos márgenes iguales a $N$.
Aquí se permite escoger el primer punto local. Todos los pesos son libres.
El propio $M$ sólo fija qué aristas quedarán omitidas.

En un ciclo de $2m$ puntos sea $S$ la antípoda de $M$.
Para $1\le j<m$, sea $K_j$ el arco impar concéntrico en $S$ de longitud $2j-1$.
Sean $l_j,r_j$ sus dos vecinos. $M$ no pertenece a esos tres conjuntos.
Cada color tiene exactamente uno de los cortes $K_j+l_j,K_j+r_j$.
Al cambiar de nivel ganan una arista verdadera de su respectivo color.

Si $N\notin K_j$, fijemos el prefijo impar $I_j=K_j$.
Si $N\in K_j$, tomemos
$$I_j=(K_j-\{N\})+\{F_j\},$$
donde $F_j$ es el máximo bajo fuera de $K_j$.
Existe porque quedan al menos las dos puntas, ambas diferentes de $M,N$.
Desempatemos según un orden total.
Los prefijos impares son anidados. Durante la segunda fase, $F_j$ permanece o entra a $K_{j+1}$.
También hay inclusión al entrar $N$ por primera vez.

Cuando $N$ está fuera de $K_j$, los dos cortes superan a $I_j$ hasta en $N$.
Cuando está dentro, su diferencia vale $N+w_e-w_{F_j}$ para alguna punta $e$.
Vale entre cero y $N$: $F_j$ domina ambas puntas y $N$ domina a $F_j$.

Entre dos prefijos impares, seleccionemos primero el menor de los dos puntos nuevos.
En la primera fase ordinaria son exactamente las dos puntas.
En el cambio de fase, una punta es $N$ y la otra está entre los dos nuevos.
Por tanto el punto agregado no pesa más que ninguna punta.
En la segunda fase, ambas puntas pasan a $K_{j+1}$.
La punta menor es nueva, salvo que ya coincida con $F_j$.
En tal caso ambas puntas tienen peso máximo y cualquier nuevo punto pesa hasta ese máximo.
Así el prefijo par cabe en ambos cortes, usando también $F_j\le N$ en la segunda fase.
La cota superior de la ventana ya vale para el prefijo impar anterior.

En el último nivel, el siguiente prefijo deberá contener todos los bajos.
Si $N$ está fuera de $K_j$, la otra punta es el único bajo faltante.
Si $N$ está dentro, falta la menor punta, pues la otra es $F_j$.
Se aplican las mismas comparaciones.
El primer punto local es $S$ si $S\ne N$, o un máximo bajo si $S=N$.
Para un ciclo doble no hacen falta pisos locales. $\square$

Por consiguiente, cuando $f$ está en una componente libre, se recorren primero todas las componentes libres.
Después cualquier ciclo principal con ambas guardas se completa mediante el lema.
No hace falta acotar su longitud.
Si $S=f$ también sirve empezar en ese punto. Si $S=N$ se empieza en el máximo bajo.

**Corolario.** En la familia de tres centros, cualquiera de estas condiciones basta sin limitar las masas inferiores.

1. El valor máximo tiene al menos tres copias.
2. El máximo es único y el segundo valor tiene al menos dos copias.
3. El máximo tiene dos copias y el siguiente valor tiene al menos tres.
4. Los dos valores mayores son únicos y el tercero tiene al menos tres copias.

Para la primera condición, usemos el argumento previo de distribución de tres máximos.
Para la segunda, dividamos primero los ciclos por repeticiones de igual paridad.
Con dos submáximos fuera del ciclo de $M$, elijamos allí $N,f$.
Con uno dentro y otro fuera, elijamos $N$ dentro y $f$ fuera.
Con todos dentro, son exactamente dos de paridades distintas; elijamos $N$ de la paridad de $M$.
La tercera condición permite elegir $f$ fuera del ciclo de las dos guardas cuando están juntas.
Cuando están separadas podemos intercambiar sus nombres.
En la cuarta, el ciclo de $M$ contiene a lo sumo dos copias del tercer valor.
Elegimos $f$ fuera de él. Los barridos separados o el nuevo lema terminan cada caso.
Se aplican las convenciones sobre la posible pareja mayor compartida y su reinserción centrada.

[Control por umbrales](ciclo_sin_inicio.py) · [Registro](ciclo_sin_inicio.log)
