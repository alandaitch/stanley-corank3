# Seis comparaciones por sitio para conservar las formas de masas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Tomemos $h$ sitios positivos rotulados en tres coordenadas, de suma común $n$.
Cada sitio es una terna de exponentes maximales aumentados en uno.
Trabajemos primero en una cámara de órdenes estrictos realizables en los tres ejes.
Usamos las formas de [Isometría de las masas](ISOMETRIA_MASAS.md), §3.
Los empates se admitirán por clausura.

Para cada ausente mínimo $b$ tenemos una entrada $m_b=n-|b|$.
Para cada sitio $p$ y eje $i$ tenemos una duración $d_i(p)$ y el vector
$$
 c(p,i)=p-d_i(p)e_i.
$$
El vector $b$ es un multigrado positivo del numerador $G$ de la referencia.
El vector $c(p,i)$ es uno negativo.
Cada coordenada de ambos es cero o una coordenada de sitio en su mismo eje.
Se usan esas formas lineales incluso fuera de la cámara inicial.
Llamaremos **incidencia** a una pareja con $b\le c(p,i)$ en la cámara inicial.

**Teorema candidato a mano.** Hay exactamente $6h$ incidencias, contando sus índices.
Para ellas pidamos
$$
                     m_b\ge d_i(p).                                 \tag{1}
$$
No se pide nada para las demás parejas.

- Cada desigualdad compara una coordenada de un sitio con cero u otra coordenada del mismo eje.
  Pueden repetirse comparaciones.
- En todo este cono cerrado valen las formas iniciales del numerador.
  No se necesitan los órdenes iniciales completos ni positividad adicional.
  En el interior se conservan también las incidencias al cruzar a otras cámaras.
- Para datos matroidales fijos y emparejamiento fijo, cada vértice del politopo de (1) admite rigidificación.
  En cualquier vértice entero levantado según [Descenso modular](DESCENSO_RIGIDO.md) funciona ese descenso.
- Para los siete sitios de [Rigidificación](RIGIDIFICACION.md), §6, el intervalo nuevo tiene extremos enteros.
  Allí los dos extremos para órdenes fijos y los dos para los signos de todas las parejas eran fraccionarios.

Esto no prueba que siempre haya un vértice entero.
La lista de incidencias depende de la cámara de partida.
En la frontera se siguen usando sus etiquetas, que pueden cancelar términos del numerador.

## 2. Cada duración tiene dos incidencias

Fije $p,i$ y escriba $c=c(p,i)$.
Sean $j,k$ los ejes restantes.
Para razonar con monomios tome primero sitios enteros en la cámara.
Existen por apertura, racionalidad y dilatación.
Por Isometría, §2, $c-e_j$ y $c-e_k$ son ausentes, mientras $c-e_j-e_k$ está presente.
Si $c_i>0$, el vecino $c-e_i$ está presente.

Todo ausente mínimo $b\le c$ conserva la coordenada $i$.
Solo puede reducir una de las coordenadas $j,k$.
Como $c$ no es mínimo, debe reducir exactamente una.
En cada una de las dos direcciones existe un único ausente mínimo.
Se obtiene disminuyendo esa coordenada hasta el menor valor que todavía da un ausente.
Cualquier disminución de otra coordenada admisible daría un monomio presente por las propiedades de los vecinos.
Esto prueba la cuenta.
Como solo se usaron órdenes, la misma selección de formas vale en la cámara real.

Cuando se disminuye $j$ se tiene
$$
 m_b-d_i(p)=|c|-|b|=p_j-b_j.
$$
La comparación es estricta en la cámara inicial.
Para cada sitio y cada coordenada hay dos comparaciones de esa forma.
Siguiendo una de ellas desde $p_j$ en sentido descendente se llega a cero.
En efecto, el valor inicial en la cámara disminuye estrictamente en cada paso.
Por tanto (1) implica la no negatividad de todas las coordenadas.
Su versión estricta implica positividad.

## 3. Paso entre cámaras

Sea $\Omega$ el cono abierto de desigualdades (1) estrictas en el espacio de suma común variable.
Contiene toda la cámara inicial.
Usamos la separación de cruces de [Rigidificación](RIGIDIFICACION.md), §2.

En una pared simple escribamos, permutando ejes y sitios,
$$
 p=(a,b_2,b_3),\qquad q=(A,B,C),\qquad a<A,\quad b_2>B,\quad b_3<C.
$$
Las coordenadas $a,A$ son consecutivas y van a intercambiarse.
Los demás órdenes se mantienen.

**Si no hay bloqueador**, ningún sitio $r$ cumple $r_1>A,r_2>B,r_3>b_3$.
Escriba
$$
 R=\max(\{0\}\cup\{s_3:s_1>A,\ s_2>B\}).
$$
Por la referencia, $(a,B,R)$ es un ausente mínimo.
El vector $c(q,3)$ es $(A,B,R)$.
Por tanto son incidentes y (1) estricta exige $A>a$.
No se puede efectuar ese cruce dentro de $\Omega$ si se conservaron las incidencias anteriores.

**Si hay bloqueador**, las duraciones se conservan y por tanto también todos los vectores $c$.
Se conservan igualmente los vectores $b$ de los ausentes mínimos como formas coordenadas.
Para verlo aplique el mismo argumento de inclusión y exclusión de la referencia en tres variables.
Las únicas intersecciones que pueden cambiar sus mínimos contienen simultáneamente $p,q$.
Agregar o quitar el bloqueador no cambia esos mínimos en ninguno de los lados.
Se cancelan en parejas.
Restituyendo los términos negativos y los sitios se obtiene la misma lista positiva de vectores.
Esta identificación vale como identidad de formas.
Basta comparar exponentes en puntos genéricos de cada abierto, antes de realizar las sustituciones de valores.
La inclusión y exclusión formal ya es idéntica en ambos abiertos.

Falta ver que no cambien las incidencias.
Una comparación $b\le c$ que cambiara tendría que comparar $a,A$ en la primera coordenada.
En las restantes se cumplirían $b_2^{\rm aus}\le c_2$ y $b_3^{\rm aus}\le c_3$.
Aquí los superíndices distinguen las coordenadas del ausente de las del sitio $p$.
El sitio que da la primera coordenada del ausente supera estrictamente al ausente en las otras dos.
El sitio que da la primera coordenada de $c$ domina débilmente a $c$.
Esto último vale también si es el sitio que alcanza el máximo en la definición de la duración.
Por tanto el ausente queda, en las coordenadas segunda y tercera, bajo los mínimos $B,b_3$.
El bloqueador lo cubriría estrictamente en los tres ejes, imposible.

Una trayectoria poligonal genérica en $\Omega$ cruza solo paredes simples.
Las dobles viven en codimensión al menos dos en el espacio ambiente de suma común.
Las formas iniciales y las incidencias se conservan por inducción sobre los cruces.
Por convexidad se alcanza cualquier punto sin empates de $\Omega$.
Aproxime ahora cualquier punto de la clausura por esos puntos y extraiga una subsucesión en una misma cámara.
Así se obtiene una cámara con las mismas formas e incidencias cuya clausura contiene el punto.
La clausura es exactamente el cono de desigualdades débiles (1), pues contiene un punto estricto.
Esto prueba el resultado sobre los numeradores.

## 4. Vértices y descenso

Fije las ecuaciones de Isometría, §5, con sus datos y parejas.
El dominio (1) es compacto tras fijar $n$, por no negatividad y suma común.
En las soluciones no hay coordenadas nulas ni sitios coincidentes.
En efecto, el coeficiente de grado $n$ exige $h$ sitios distintos no vacíos.
El §3 permite aplicar esa cuenta por inclusión y exclusión en todo el dominio.

En cualquier vértice, toda dirección libre no nula altera al menos una igualdad activa de (1).
En caso contrario se podría avanzar y retroceder ligeramente en esa dirección.
El intercambio de [Rigidificación](RIGIDIFICACION.md), §4, incorpora tal igualdad y reduce en uno la dimensión libre.
El nuevo núcleo queda contenido en el anterior y se preserva la isometría reducida.
Repita en el mismo vértice hasta anular el núcleo.
No se necesitó fijar signos para las parejas no incidentes.

Para [Descenso modular](DESCENSO_RIGIDO.md), §3, use las mismas igualdades y reemplace las desigualdades de orden por (1).
Conserve todas las ecuaciones matroidales, incluso las redundantes.
Simplifique primero (1) usando $|p|=n$, como en el §2.
En las $3h$ coordenadas independientes, cada fila simplificada tiene norma uno a lo sumo dos.
Las cotas de los determinantes no cambian.
Cada vértice del sistema perturbado desciende a un vértice con las mismas partes fraccionarias.
Si era entero, el §3 da el numerador correcto también abajo.

## 5. Siete sitios

Use [Coordenada libre](COORDENADA_LIBRE.md), con su notación y sus pesos enteros positivos.
Aquí $c$ indica el parámetro, no el multigrado de una duración.
Tome las incidencias de la cámara de [Rigidificación](RIGIDIFICACION.md), §6.
Sus datos iniciales son $a_l=513-2^{l+1}$ y $c=1712$.
Conserve las formas y parejas de esa cámara al cambiar los pesos.
Las ecuaciones dejan exactamente la recta de sitios parametrizada por $c$.
En efecto, el núcleo tiene dimensión uno por la referencia.
Las fórmulas de Coordenada libre satisfacen las igualdades idénticamente.

**Cuenta a mano para todos los pesos.**
Tome $i,j,k$ cíclicos y escriba las coordenadas en ese orden.
Por expansión de (5) de Coordenada libre, los quince ausentes se leen como
$$
 (A_i,0,0),\quad(0,y_{ij},x_{jk}),\quad(0,x_{kj},y_{ik}),\quad
 (u_i,x_{kj},z_k),\quad(u_i,z_j,x_{jk}).
$$
Recorra los tres valores de $i$.
Para cada multigrado negativo disminuya una sola coordenada según el §2.
La tabla da las dos diferencias obtenidas.

| Multigrado | Una diferencia | Otra diferencia |
|---|---|---|
| $c(C,i)$ | $z_j-x_{kj}$ | $z_k-x_{jk}$ |
| $c(Q_i,i)$ | $x_{ij}-u_j$ | $x_{ik}-u_k$ |
| $c(Q_i,j)$ | $A_i-y_{ji}$ | $x_{ik}$ |
| $c(Q_i,k)$ | $A_i-y_{ki}$ | $x_{ij}$ |
| $c(P_i,i)$ | $y_{ij}-x_{kj}$ | $y_{ik}-x_{jk}$ |
| $c(P_i,j)$ | $u_i$ | $y_{ik}-z_k$ |
| $c(P_i,k)$ | $u_i$ | $y_{ij}-z_j$ |

Son precisamente las comparaciones
$u_l\le x_{il}\le z_l\le y_{il}\le A_l$ para $i\ne l$,
junto con consecuencias de ellas y de $u_l>0$.
Por tanto resulta el intervalo $[L,U]$ de (3) de Coordenada libre.
Siempre que sea no vacío, sus extremos son enteros.

**Ejemplo inicial.**
Las 42 diferencias de (1) tienen quince pendientes $-1$, doce pendientes cero y quince pendientes $1$.
Al intersectar las desigualdades se obtiene exactamente
$$
                         1511\le c\le1932.
$$
En particular ambos extremos dan sitios enteros.
Cada extremo permite rigidificar por el §4.
Los intervalos anteriores eran $[3421/2,3433/2]$ para los órdenes y $[3407/2,3427/2]$ para los signos fijados.
Los dos métodos anteriores eran suficientes para rigidificación real.
La ampliación permite en este ejemplo obtener vértices enteros dentro de un solo dominio.

El [programa](control_incidencias_activas.py) calcula los ausentes mínimos por producto de cadenas.
Encuentra las incidencias por comparación de los tres multigrados coordenados.
Evalúa cada diferencia afín en $1712$ y $1713$ y obtiene los extremos por fracciones exactas.
El [registro](incidencias_activas.log) incluye también un control auxiliar sobre anticadenas.
Se fijó el primer orden para uno a cuatro sitios.
Se probaron 172 triples de órdenes sin dominación, sin exigir suma común en ese control.
Hubo 150 cruces dirigidos con bloqueador y 924 sin él.
Estas comprobaciones no intervienen en las pruebas.
