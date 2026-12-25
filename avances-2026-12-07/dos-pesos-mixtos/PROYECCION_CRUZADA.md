# Proyección del caso cruzado sobre dos parejas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y alcance

Trabajamos en el [puente](DOMINANCIA_DE_UN_LADO.md), con ternas, orden puro y pila de un lado.
Usamos el [caso cruzado](CASO_CRUZADO_TRES_TERNAS.md), el [caso A](CASO_CRUZADO_CASO_A.md) y el [caso B](CASO_CRUZADO_CASO_B.md).

**Teorema de la proyección cruzada.** Los dos puntos son candidatos asistidos por cómputo.

1. En el caso B, toda disposición cerrada cumple $p=m$.
   Vale para toda cima $c$, sin la Hipótesis U.
2. Supongamos la [Hipótesis U](PASO_POR_CLASES.md), con $K=4$.
   En el caso A, toda disposición viva en la excepción tiene cadena de tres pasos.
   Vale para toda cima $c$.

El primer punto incluye las disposiciones cerradas sin predecesor.
El segundo extiende la Consecuencia A4, punto 1, antes limitada a $c\le12$.
U tiene [prueba candidata](DOS_PAREJAS.md), [auditoría](AUDITORIA_HIPOTESIS_U.md) y [complementos](COMPLEMENTOS_HIPOTESIS_U.md).
Conservamos explícita esa dependencia.

**Consecuencia para un primer prefijo malo.** Supongamos U.
Si la cima cierra tres ternas y $c-1$ cierra una, entonces

- $c-2$ cierra al menos tres ternas,
- $\{c-3,c-2,c-1\}$ es una terna.

En efecto, la Consecuencia V del caso cruzado deja los casos A y B.
En A, una pila hasta $c-2$ proporciona una disposición viva en la excepción.
El punto 2 prolonga esa pila desde $c-3$ hasta $c$.
Esto contradice la elección del prefijo.
En B, la disposición de $c-2$ de esa pila es cerrada.
El punto 1 da la terna indicada.

El caso B sigue abierto.
Estos resultados no prueban Stanley en corrango tres ni la Conjetura A.

## 2. Notación y dos operaciones

Seguimos el §1 del caso A.
Sean $m=c-3$, $n=c-2$ y $g=c-1$.
La palabra $W_k$ tiene las letras $0,\ldots,k-1$.
Una disposición ordena sus bloques, de una o dos letras.
Un prefijo termina entre bloques.
Contamos el vacío y el total.

Escribimos $D,C,B,E$ para las disposiciones de $W_m,W_n,W_g,W_c$.
En cada paso se agrega la letra máxima $h$.
Cada prefijo $P$ del origen necesita un prefijo $V$ del destino que lo sirva.

- (i) $|V|=|P|$ y $P\preceq V$.
- (ii) $|V|=|P|+1$ y $V\preceq P\cup\{h\}$.

El orden de Gale $\preceq$ compara letras ordenadas crecientemente, posición por posición.
Llamamos viva a $D$ si existe $D\to C$.
Llamamos cerrada a $C$ si no existe $C\to B\to E$.
En otro caso es abierta.

La ventana es $q=(p,w,x,y)$, con cuatro letras distintas de $W_n$.
Se cumple $p>x,y$.
La única pareja de $W_g$ es $\{p,n\}$.
Las parejas de $W_c$ son $\{x,n\},\{y,g\},\{p,w\}$.
La compatibilidad exige que dos ternas distintas compartan como máximo un punto.
Por tanto $p,x$ son sueltas en $W_n$.
El caso B exige al menos tres parejas en $W_n$.
El caso A exige dos parejas separadas
$$
 A=\{a,b\},\qquad H=\{e,f\},\qquad a<b<e<f.
$$
La excepción del Lema P exige una condición en $D$.
Toda letra de $D$ en $[e,f]$ cae estrictamente entre los bloques de $a,b$.

Usamos dos operaciones sobre el origen de una cadena.

- **Partir** una pareja en dos sueltas vecinas, en cualquier orden.
  Volver a unirlas solo quita un prefijo.
- **Quitar** una suelta ausente de todas las parejas posteriores.
  Conservamos las letras nuevas de cada paso.
  Renumeramos por peso.
  El [Lema H y su corolario](TRES_PASOS_DOS_PAREJAS.md) reinsertan la letra mediante servidores sucesivos.

Así, una cadena después de las operaciones da otra antes.
En particular, cada proyección de una cerrada sigue cerrada.
En una proyección de $C$ conservamos siempre $q$.
Se pueden partir parejas y borrar sus letras ajenas a $q$.
En este uso solo necesitamos las tres palabras desde $W_n$.

## 3. La letra máxima y el caso B

**Lema del extremo pesado.** En la familia 6, toda cerrada cumple $m\in\{p,w\}$.
Si tiene al menos tres parejas, cumple $m=p$.

**Primer paso.** Si $m$ estuviera fuera de $q$, partiríamos todas las parejas.
Conservaríamos solo las letras de $q$ y $m$.
Sin $m$ quedan ocho ventanas con $4!$ órdenes cada una.
De las 192 listas, 80 son cerradas.
Agregar la máxima en cualquiera de los cinco huecos abre las 80.
Una abierta sigue abierta al insertar una suelta por el Lema H.
Esto contradice el cierre de la proyección.
Como $p>x,y$, solo quedan $m=p$ y $m=w$.

**Segundo paso.** Supongamos $m=w$.
Conservemos dos parejas cualesquiera y las letras de $q$.
Partamos las otras parejas y quitemos las sueltas fuera de $q$.
La tabla incluye todas las parejas, aun las no separadas.
En cada cerrada, $x$ cae estrictamente entre las dos parejas.

| Letras conservadas | Disposiciones | Cerradas | Cerradas con $x$ fuera |
|---|---|---|---|
| 6 | 1 440 | 0 | 0 |
| 7 | 28 800 | 24 | 0 |
| 8 | 151 200 | 48 | 0 |

Con tres parejas, dos quedan del mismo lado de la suelta $x$.
Conservemos esas dos.
La proyección contradice la tabla.
Esto prueba el lema y el punto 1. $\square$

**Parte por cómputo.** [Control](control_maximo_cruzado.cpp) y [registro](maximo_cruzado.log).
El programa genera emparejamientos, ventanas compatibles y permutaciones de bloques.
Exige que cada letra fuera de $q$ esté emparejada antes de agregar la máxima.
En el segundo paso exige además $w$ máxima.
Verifica directamente cada cadena encontrada.
Solo necesitamos las respuestas positivas para excluir las formas prohibidas.

## 4. Las dos parejas separadas

Conservemos en $C$ las parejas $A,H$ y las cuatro letras de $q$.
Puede haber coincidencias entre ambos conjuntos de letras.
Llamemos básica a esta proyección.
En cada tabla usamos los rótulos renumerados, con $m$ máxima de esa proyección.
El §3 garantiza que la máxima original se conserva al proyectar una cerrada manteniendo $q$.
El [control principal](control_proyeccion_cruzada.cpp) obtiene la tabla siguiente.
El [registro](proyeccion_cruzada.log) incluye también las extensiones del §6.

| Letras | Disposiciones | Cerradas | Con $m=w=f$ entre las cerradas |
|---|---|---|---|
| 6 | 2 880 | 24 | 0 |
| 7 | 67 200 | 392 | 8 |
| 8 | 403 200 | 1 888 | 0 |

**Propiedades necesarias, asistidas por cómputo.** En toda cerrada básica se cumple $\min(p,w,x,y)>b$.
Si $w$ es máxima y suelta, se cumple $f<\min(x,y)$.
Si la máxima es $m=w=f$, se cumple $e<\min(x,y)$ y $H$ ocupa una punta.
En este último caso, $H$ sigue en esa punta en la cerrada original.
En efecto, probamos agregar una suelta exterior a esa punta.
El rango agregado puede ser cualquiera menor que la máxima.
Las $8\cdot7=56$ ampliaciones son abiertas.
Una letra exterior en la cerrada original daría una de esas ampliaciones por proyección.

El control también prueba agregar una máxima suelta a cada cerrada básica.
Las 15 688 ampliaciones son abiertas.
El primer paso del §3 ya basta para esta conclusión.

## 5. Cuando $m$ está emparejada

Este argumento no usa U.
Supongamos que $D$ es viva en la excepción y carece de cadena de tres pasos.
Elijamos $D\to C$.
Entonces $C$ es cerrada.
Si $m$ está emparejada, el §3 y la compatibilidad dan $m=w=f$.
Por el §4 podemos invertir ambas disposiciones para dejar $H$ al final.
Usamos la [inversión del puente](DOMINANCIA_DE_UN_LADO.md).

**Último bloque de $D$, a mano.** Es una pareja $Q$.
En efecto, si fuera una suelta $u$, tendríamos $u<e$ por la excepción.
El prefijo de $D$ de tamaño $m-1$ requeriría servicio por (i).
Falta el corte de tamaño $m$ en $C$.
El servicio exige
$$
 \{0,\ldots,m-1\}\setminus\{u\}
 \preceq \{0,\ldots,m-1\}\setminus\{e\}.
$$
Esto exige $u\ge e$.
La contradicción prueba la afirmación.
Por la excepción ambas letras de $Q$ son menores que $e$.

**Reducción a mano.** Conservemos $Q$ y las letras $a,b,e,p,x,y$ en $D$.
Partamos las demás parejas y quitemos las demás letras.
La excepción se conserva, pues exige separación estricta de bloques.
Quedan a lo sumo ocho letras, luego la cima reducida cumple $c'\le11$.
Mostremos que la disposición reducida sigue viva.

Sean $u,v$ los extremos de $A$ en orden de aparición.
La letra $e$ está estrictamente entre ellos.
Elijamos $s\in Q\setminus A$.
Existe porque $Q$ no contiene a $u$.
Construyamos una continuación leyendo la disposición reducida sin su último bloque.

1. Sustituyamos $u$ por el bloque $A$.
2. Sustituyamos $e$ por $s$.
3. Si $v\notin Q$, sustituyamos $v$ por la otra letra de $Q$.
4. Conservemos las demás letras y agreguemos $H$ al final.

Cada letra aparece exactamente una vez.
Antes de $u$ vale (i) por igualdad.
Desde $u$ hasta antes de $Q$ usemos el prefijo construido al terminar cada bloque.
Tiene una letra adicional.
Antes de $v$ se añade $v\le m$, y quizá se cambia $e$ por $s<e$.
Desde $v$, si aparece antes de $Q$, se añade la otra letra de $Q$.
Se mantiene el cambio $e\mapsto s$.
Así vale (ii).
El total se sirve con el total.

La Consecuencia A4 del caso A da cadena en la reducción.
Las operaciones del §2 la levantan.
Esto contradice la elección de $D$. $\square$

## 6. Cuando $m$ es suelta

**Reducción a mano, condicional a U.** Supongamos que falla el punto 2.
Elijamos un contraejemplo de menor cima.
A igualdad de cima, minimicemos las parejas de $D$.
Por A4 tenemos $c\ge13$.
Por el §5, $m$ es suelta en $W_n$.
Los §§3 y 4 se aplican a cualquier continuación de $D$.

Ninguna de las siguientes operaciones conserva la vida de $D$.

- Partir una pareja de $D$.
- Quitar una suelta de $D$ fuera de $A,H,q$.

Ambas conservan la compatibilidad, la separación y la excepción.
Si conservaran la vida, la minimalidad daría una cadena en el caso reducido.
El §2 levantaría la cadena al contraejemplo.

Consideremos ahora solo el primer paso $D\to C$.
Olvidemos la ventana $q$ durante esta reducción.
Es el [paso abstracto](PASO_POR_CLASES.md), con letra nueva suelta $m$.
Partamos parejas y quitemos sueltas ajenas a $A,H$, conservando la vida, hasta obtener un mínimo $D_0$.
Ahora sí se permite quitar letras de $q$.
U da $|D_0|\le8$, contando letras.

**Recuperación de las marcas.** El núcleo $D_0$ se obtiene partiendo algunas parejas originales y borrando sueltas.
Se pueden efectuar primero todas esas particiones para describir el resultado.
En efecto, ninguna operación crea parejas.
Reinsertemos en $D_0$ las letras borradas de $q$ en sus lugares relativos.
Se insertan como sueltas.
No caen dentro de ninguna pareja conservada.
La disposición resultante es viva por el Lema H, aplicado solo al primer paso.
Es compatible con la ventana, porque solo perdimos parejas originales y letras ajenas a $q$.
Sigue en la excepción.
Toda cadena suya se levantaría al contraejemplo original.
Por minimalidad no se perdió ninguna letra ni se partió ninguna pareja al final.
Así $D$ es $D_0$ con esas inserciones.

Como $m=p$ o $m=w$, solo tres letras de $q$ están en $D$.
Por tanto
$$
 10\le |D|=c-3\le |D_0|+3\le11.
$$
Bastan los núcleos de siete u ocho letras y las cimas 13 y 14.

**Base asistida por cómputo.** El control recorre los siguientes conjuntos.

1. Elige $a<b<e<f$ en el núcleo y agrega una máxima suelta al destino.
   Genera todos los emparejamientos del origen, sin repetir las parejas del destino.
   Permuta sus bloques y exige la excepción, con $a$ anterior a $b$ por inversión.
   Conserva los orígenes vivos sin partición ni borrado que mantenga la vida.
   Obtiene 156 núcleos de siete letras y 32 de ocho.
   Cuenta rótulos concretos y permite cualquier cantidad de parejas.
2. Agrega dos o tres sueltas hasta alcanzar diez u once letras.
   Elige sus rangos por encima de $b$, por el §4.
   Intercala esas letras en todos los órdenes y huecos, sin partir bloques.
   Exige la excepción.
3. Considera todas las ventanas de la familia 6 que contienen las letras agregadas.
   Exige $m=\max(p,w)$ y $\min(p,w,x,y)>b$.
   Para $w=m$ exige $f<\min(x,y)$.
   Exige $p,x$ sueltas en $W_n$.
   La compañera de $m$ en $\{p,w\}$ debe ser suelta en $D$.
   Es la condición pendiente de compatibilidad con $W_m$.
4. Descarta las disposiciones con una partición viva.
   Para cada suelta ajena a $A,H$ prueba si su borrado mantiene la vida.
   Si la mantiene, exige que pertenezca a $q$.
   Las letras agregadas ya están en $q$ y no necesitan esta prueba.
5. Busca una continuación $C$ con proyección básica abierta.
   Si hace falta, conserva una suelta adicional en la proyección.
   Verifica $D\to C$ directamente.
   La proyección abierta da $C\to B\to E$ por el §2.

El programa elige los rangos y filtra las ventanas antes de intercalar los bloques.
Omite las intercalaciones cuando ninguna ventana pasa el filtro del paso 3.
Los conteos incluyen repeticiones por las elecciones de núcleo e inserciones.
La segunda columna cuenta orígenes antes del paso 4, sin multiplicar por ventanas.
La tercera cuenta pares de origen y ventana después de ese paso.

| $c$ | Orígenes | Pares | Proyección básica suficiente | Con una suelta adicional | Sin cadena |
|---|---|---|---|---|---|
| 13 | 1 707 456 | 4 350 516 | 4 349 652 | 864 | 0 |
| 14 | 858 960 | 1 915 968 | 1 915 968 | 0 | 0 |

Así no queda contraejemplo mínimo.
Esto prueba el punto 2 bajo U. $\square$

## 7. Control y límites

Los dos programas incluyen [el control del caso A](control_caso_a.cpp).
Usan su motor y su comprobación directa de las transiciones.
Para la vida usan el recorrido de subconjuntos de bloques.
Al agregar un bloque, se revisan los cortes que ya no admiten servidores futuros.
El paso 1 del §6 necesita detectar también los orígenes sin continuación.
En el paso 4, cada descarte usa una reducción con continuación.
La [revisión independiente](REVISION_PROYECCION_CRUZADA.md) usa otro programa.

La clave de una proyección básica codifica $q$ y las parejas de extremos de cada bloque.
Una suelta repite su rango.
La clave empieza por uno y sigue en base ocho.
Usa a lo sumo cuatro dígitos de ventana y doce de bloques.
Cabe en 64 bits.
Dos claves iguales recuperan la misma ventana y la misma disposición renumeradas.

**Intento insuficiente.** La proyección básica sola deja 864 pares en el §6.
En el control, la suelta adicional resuelve esos pares.
No inferimos que toda ventana admita esa reducción.
**Corrección durante la revisión.** El §4 pedía inicialmente solo $w=f$.
Esa condición falla con $A=\{0,1\}$, $H=\{2,3\}$ y $q=(5,3,4,2)$.
La disposición $[0\,1]\ 5\ 4\ [2\,3]$ es cerrada, con $e=y$.
El §5 y el control exigen desde el inicio que $w=f$ sea máxima.

El control no recorre todas las disposiciones de trece o catorce puntos.
Tampoco recorre la clase $(12,3)$ del caso B.
El punto 1 no usa ningún enumerador de predecesores.

**Reproducción.** Ejecutar en la carpeta de la nota.

```sh
c++ -O3 -std=c++17 control_maximo_cruzado.cpp -o maximo
./maximo
c++ -O3 -std=c++17 control_proyeccion_cruzada.cpp -o proyeccion
./proyeccion
```
