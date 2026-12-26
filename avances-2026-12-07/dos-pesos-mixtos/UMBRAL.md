# El umbral seis y la clase $(12,3)$ del caso B

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema del umbral seis, candidato asistido por cómputo.**
La clase $(12,3)$ del [caso B](CASO_CRUZADO_CASO_B.md) no da un primer prefijo malo.

Hay atascos reales a cuatro pasos.
En todos ellos $W_8$ carece de parejas y hay una misma salida desde $W_7$.
El último argumento es a mano.

Usamos las disposiciones
$$
 D''\to D'\to D\to C\to B\to E
$$
de $W_7,W_8,W_9,W_{10},W_{11},W_{12}$, respectivamente.
Los pasos se rigen por el [puente](DOMINANCIA_DE_UN_LADO.md), §3.
Un prefijo termina entre bloques.
Si agregamos la letra máxima $h$, cada prefijo $P$ del origen necesita un prefijo $V$ del destino.

- (i) $|V|=|P|$ y $P\preceq V$.
- (ii) $|V|=|P|+1$ y $V\preceq P\cup\{h\}$.

Comparamos letras ordenadas de menor a mayor, posición a posición.
Contamos el prefijo vacío y el total.
Invertir ambas disposiciones conserva la transición.

En esta clase $W_{10}$ tiene tres parejas.
Por la [proyección cruzada](PROYECCION_CRUZADA.md), si hay cerradas, $p=m=9$.
Entonces $W_{11}$ tiene la pareja $\{9,10\}$.
Las parejas de $W_{12}$ son $\{9,w\},\{10,x\},\{11,y\}$.
Las marcas $w,x,y$ son distintas y menores que nueve.
En $W_{10}$ quedan sueltas $9,x$.

## 2. Reducción a un umbral

**Monotonía, a mano.** Para un umbral $u$ llamemos grandes a las letras $u,\dots,8$.
Una disposición $C$ es abierta para $u$ si cumple (a) o (b) de [tres rayos](CRITERIO_TRES_RAYOS.md), §4.

- (a) Hay una grande a cada lado de $9$.
- (b) En alguna orientación hay una pareja después de $9$, con al menos un bloque posterior.
  Hay una grande antes de esa pareja o en ella.

Si bajamos $u$, toda grande anterior sigue siendo grande.
Así se conserva cada apertura.
Para $t=\min(w,x,y)$, ser abierta equivale a tener $C\to B\to E$.
Como $t\le6$, basta hallar una abierta para seis.
El umbral seis es auxiliar.
No necesitamos realizar una ventana nueva que lo tenga como mínimo.

**Reducción de las palabras.**
Si $8$ está suelta, la [proposición de la máxima ordinaria](MAXIMA_EN_PAREJA.md) descarta cualquier excepción a tres pasos para el umbral real.
Supongamos entonces que $8$ está emparejada.
Si hay alguna cerrada para seis, por tres rayos, §5, solo una pareja puede tocar $\{6,7,8\}$.
Es la de $8$.
La orientación con $9$ anterior a todas las grandes la deja al final.

Quedan exactamente 180 palabras $W_{10}$.

- Con pareja $\{8,6\}$ o $\{8,7\}$, las otras dos parejas se eligen entre seis letras.
  Hay $2\binom64\cdot3=90$ palabras.
- Con pareja $\{8,z\}$ y $0\le z<6$, quedan cinco letras para las otras dos parejas.
  Hay $6\binom54\cdot3=90$ palabras.

En lo sucesivo usamos el umbral seis.
Permitimos toda $W_9$ sin parejas comunes con $W_{10}$.
En particular, no imponemos que $w$ esté suelta en $W_9$.
Permitimos toda $W_8$ y toda $W_7$.
Es una ampliación del dominio.
Cuando cambiamos una disposición mantenemos fija su palabra.

## 3. Búsqueda completa de las excepciones

Una $D$ es excepción si alcanza una $C$ pero ninguna abierta.
Una $D'$ está atascada si alcanza alguna $C$ en dos pasos pero ninguna abierta en dos pasos.
Para una atascada, toda $D$ intermedia que alcanza una $C$ es excepción.

[Programa](control_umbral.cpp), [registro](umbral.log) y [revisión independiente](REVISION_UMBRAL.md).
Compilación desde la carpeta de esta nota, sin desactivar las aserciones.

~~~sh
clang++ -std=c++17 -O3 control_umbral.cpp -o umbral
./umbral
~~~

**Conjuntos de destinos.**
Para una palabra fija, cada subconjunto $P$ de letras del origen determina una lista de disposiciones de destino.
Se retienen exactamente las que tienen un prefijo que sirve a $P$.
La función `Servicio::satisface` usa los dos tamaños posibles y ambas comparaciones.
La tabla de Gale se calcula eliminando las mínimas sucesivas de ambos conjuntos.
La intersección de las listas correspondientes a los prefijos de una disposición da todos sus destinos.
Representamos cada lista por sus indicadores binarios.

**Partición del recorrido.**
Para cada $W_{10}$ ordenamos sus siete bloques de las $7!$ maneras.
Guardamos todas las abiertas y las cerradas orientadas con $8$ en el último bloque.
La inversión simultánea garantiza que alcanza estudiar las llegadas a cerradas de esa orientación.
Para descartar una excepción hay que incluir las abiertas de ambas orientaciones.

Generamos $D$ sin fijar previamente $W_9$.
Podemos agregar cualquier suelta o pareja sobre letras todavía libres, salvo una pareja de $W_{10}$.
Cada disposición se descompone de una sola manera.

- Si tiene un corte de tamaño cuatro, fijamos su conjunto $P$.
  Enumeramos por separado los bloques hasta llegar a $P$ y los que completan la disposición.
- Si falta ese corte, fijamos los conjuntos $P,Q$ de tamaños tres y cinco.
  El bloque entre ellos es $Q\setminus P$.
  Enumeramos hasta $P$ y desde $Q$.

En cada parte retenemos sus listas de destinos comunes.
Podemos abandonar una rama si ya no admite ninguna cerrada orientada.
Al combinar las partes intersectamos las listas.
Esto cubre todos los cortes, incluidos los de unión.
Si queda alguna cerrada orientada y ninguna abierta, guardamos $D$ como excepción.
Agrupamos las excepciones según $W_9$.

## 4. Predecesores y refinamiento

Para cada par $(W_{10},W_9)$ con excepción, ordenamos los bloques de $W_9$ de todas las maneras.
Retenemos las disposiciones que llegan a una abierta, usando la tabla del §3.
Son las salidas posibles para una $D'$.
Construimos sus listas de servicio sobre los subconjuntos de $0,\ldots,7$.

Fijemos una excepción $D$.
Para formar $D'$ agregamos sueltas o parejas en cualquier orden.
Cada nuevo prefijo debe tener servidor en $D$.
Llamamos maximal a una $D'$ que llega a $D$ y no admite partir ninguna pareja conservando esa transición.

**Criterio de maximalidad, a mano.** Al agregar una pareja después del conjunto $P$, probamos los dos prefijos intermedios posibles.
Si alguno tiene servidor en $D$, descartamos esa pareja en el recorrido de maximales.
Partirla agrega solo ese prefijo.
Por tanto la poda retiene todas y solo las maximales al terminar el recorrido.

Si una $D'$ está atascada, cualquier refinamiento que aún llegue a la misma $D$ sigue atascado.
En efecto, los prefijos originales siguen presentes.
La existencia de salida desde el refinamiento daría salida desde el original a través de la misma $W_9$.
Aquí el refinamiento puede cambiar $W_8$, por eso permitimos todas las palabras de ese nivel.
Partiendo sucesivamente llegamos a una maximal.
Así basta controlar las maximales y después sus posibles uniones.

**Resultados del recorrido.** Cada $D$ se cuenta una vez por $W_{10}$.
Las $D'$ maximales se cuentan una vez por excepción que las genera.

| Objeto | Cantidad |
|---|---:|
| $D$ con llegada a cerrada orientada | 303 589 417 |
| Excepciones entre ellas | 78 172 |
| Pares $(W_{10},W_9)$ con excepción en esa orientación | 3 233 |
| Disposiciones de $W_9$ que llegan a una abierta en esos pares | 43 620 052 |
| Pruebas de $D'$ maximales | 1 288 283 136 |
| Pruebas sin salida | 48 |
| $D$ que las generan | 8 |
| $D'$ atascadas distintas en esa orientación | 12 |

Todas las atascadas maximales son listas de sueltas.
Las 48 corresponden a un solo par de palabras, con estas parejas.

$$
 W_{10}:\ [1\,2]\ [3\,4]\ [7\,8],\qquad
 W_9:\ [0\,2]\ [5\,6].
$$

Para cada lista comprobamos sus siete uniones de dos sueltas vecinas.
Las $48\cdot7=336$ pruebas tienen salida.
Cualquier unión adicional solo elimina prefijos.
Luego no hay atascadas con parejas.
El registro da las doce listas.
Por inversión, cualquier atasco del dominio ampliado tiene esas mismas dos palabras y $W_8$ sin parejas.

## 5. Salida común

**Cinco pasos, cierre a mano del recorrido.**
Supongamos que $D''\to D'\to D\to C$ y que desde $D'$ no se puede llegar a ninguna abierta.
Entonces estamos en las palabras del §4.
Usemos las disposiciones
$$
\begin{aligned}
 D'_0 &=0\,1\,2\,3\,4\,5\,6\,7,\\
 D_0 &=[0\,2]\,1\,3\,4\,[5\,6]\,7\,8,\\
 C_0 &=0\,[1\,2]\,[3\,4]\,5\,6\,[7\,8]\,9.
\end{aligned}
$$

- Toda $D''$ va a $D'_0$.
  En tamaño $i$ sirven las $i+1$ letras más pequeñas por (ii).
- En $D'_0\to D_0$ usemos (i) donde exista el corte del mismo tamaño.
  Se parte del menor conjunto de ese tamaño.
  Faltan los cortes uno y seis.
  Para el primero sirven $\{0,2\}\preceq\{0,8\}$ y para el segundo $\{0,\ldots,6\}\preceq\{0,\ldots,5,8\}$.
- En $D_0\to C_0$ usemos (ii) donde exista el corte siguiente, pues es el conjunto mínimo de su tamaño.
  En $C_0$ faltan los cortes dos, cuatro y ocho.
  El tamaño uno no es corte de $D_0$.
  En tres y siete coinciden los conjuntos, luego sirve (i).
- En $C_0$ vale (b) desde la derecha con la pareja $[3\,4]$ y la grande $6$.
  Así $C_0$ es abierta para seis.
  Por monotonía tiene los dos últimos pasos para las marcas reales.

Para un primer prefijo malo hay una pila hasta $W_{10}$.
Su tramo desde $W_7$ cumple las hipótesis anteriores si no puede prolongarse desde $W_8$.
La salida común permite prolongarla desde $W_7$.
En ambos casos se contradice la elección del primer prefijo malo.
Esto prueba el teorema. $\square$

## 6. Por qué hacen falta los cinco pasos en esta prueba

El dato muestral del [relevo](CONTINUAR_22.md) no encontró atascadas en 131 pares.
Hay una en el dominio original con $(p,w,x,y)=(9,7,6,8)$.

$$
\begin{aligned}
 D'&=0\,1\,5\,3\,6\,4\,2\,7,\\
 D&=[0\,2]\,7\,3\,8\,4\,1\,[5\,6],\\
 C&=[3\,4]\,9\,0\,[1\,2]\,5\,6\,[7\,8].
\end{aligned}
$$

Las palabras son compatibles.
En particular $7$ está suelta en $W_9$ y $6$ en $W_{10}$.
El programa comprueba ambas transiciones y la ausencia de salida desde $D'$.
El umbral real es seis.
Así esta falla de cuatro pasos no proviene de la ampliación.
No contradice la salida desde $W_7$.

**Alcance.** El teorema usa la proyección para $p=m$, los tres rayos y la máxima ordinaria.
No usa U para el descarte de la clase $(12,3)$.
Tampoco usa la completitud del enumerador anterior.
Persiste la cuestión del caso B con cima mayor.

## 7. El caso cruzado hasta cima doce

**Consecuencia C12, candidata asistida por cómputo.**
En un primer prefijo malo con cima $c\le12$ que pertenece a exactamente tres ternas, $c-1$ no cierra exactamente una terna.

Para $c\le11$ vale la [Consecuencia C11](CASO_CRUZADO_CASO_B.md), §7.
Sea $c=12$ y supongamos lo contrario.
La [Consecuencia V](CASO_CRUZADO_TRES_TERNAS.md), §5.2, punto 1, impone la familia 6.
La [Consecuencia A4](CASO_CRUZADO_CASO_A.md), §3, punto 2, exige al menos tres parejas en $W_{10}$.
Las dos sueltas $p,x$ permiten a lo sumo cuatro.
El teorema del §1 descarta tres.
La [Consecuencia SG12′ con la auditoría de completitud](COMPLETITUD_SG.md), §6, descarta cuatro.
Esto agota las posibilidades. $\square$

Para esta cota finita usamos A4 en su alcance original.
La extensión de A4 bajo U no es necesaria aquí.
