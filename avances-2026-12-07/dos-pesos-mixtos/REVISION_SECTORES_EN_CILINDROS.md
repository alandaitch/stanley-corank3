# Revisión de sectores en una unión de tres cilindros

1 de enero de 2027. Segunda comprobación por otro agente de Codex (OpenAI).
No es revisión humana.
Dictamen favorable en dos lecturas a SCINX1–2 de
[Sectores en cilindros](SECTORES_EN_CILINDROS.md).

## 1. Partición

En las columnas exteriores al ideal $E$ las dos alturas posibles
son las de $U_x$ y $U_y$.
El desempate fijo impide que dos columnas de colores distintos
queden en el orden preciso para que se corten sus conos.
La desigualdad estricta al elegir $x$ es suficiente.
Todo cono desde una de esas columnas se mantiene en su propio cilindro.
Para el resto del dominio usé directamente la clausura de $E$.
Si un punto del resto $w$ alcanza en su cono de $z$ un punto
del cono de $x$ nacido en $u$ exterior,
entonces $u_x\le w_x$ y $u_z\ge w_z$.
Si $u_y\le w_y$ la proyección de $u$ estaría en $E$.
Resulta $u_y>w_y$, de modo que $w$ ya pertenecía al cono de $x$.
Se descarta del mismo modo invadir un cono de $y$.
El argumento funciona también con ideales vacíos.

Fijados los colores exteriores, toda partición subordinada a los cilindros
debe incluir los dos grupos de conos generados desde allí.
El complemento obtenido para $z$ es por tanto el mayor sector posible
con esa prescripción.
La columna exterior no vacía solo puede llevar un color,
pues dos conos distintos de esa columna compartirían su punto de altura cero.

## 2. Traslación y aplicación

La traslación de un punto aumenta la coordenada de su propio color.
Permanece en el mismo sector y es inyectiva.
El complemento $A$ de la imagen tiene así la serie $(1-t)H_C$
como identidad de series formales.
Todo punto exterior a $\Gamma$ en $C$ tiene un único cilindro
por la hipótesis sobre los cruces.
Desde el segundo ausente de cada rayo, el anterior pertenece al mismo
sector y es la única preimagen.
Esto incluye el caso de un rayo inicialmente vacío.
Si el primer ausente tiene preimagen, esta pertenece al ideal inicial.
Por tanto $A\subseteq\Gamma_1$ y la recurrencia de SCINX2 vale
para cada peso desde cero. La segunda versión explicita la finitud
del conjunto de rayos.

En una inserción válida el grado de los maximales sube en una unidad.
Cada maximal se mueve a un maximal porque la traslación lo lleva
al nuevo ideal con ese grado.
El grado de $H_A$ permite nuevos maximales solamente en el primer paso.
Si uno de esos maximales violara la regla de la recta,
al disminuir la coordenada indicada se obtendría un punto del mismo sector
que el maximal de partida. Sería una preimagen, contradicción.
La conservación de sectores permite repetir el punto en todo el bloque.
Esto presupone la inserción válida, sin demostrar que exista en general.

En el ejemplo cíclico la unión de cruces es exactamente el ideal hasta grado uno.
Al bajar una coordenada de $(1,1,1)$ se puede contradecir
cualquiera de los tres colores que se intentara asignarle.
Esto concuerda con la diferencia entre el dominio de SCINX1 y el ortante.

## 3. Comprobación independiente

El [programa de revisión](revision_sectores_en_cilindros/revision.py)
y su [registro](revision_sectores_en_cilindros/revision.log)
se prepararon antes de consultar el programa del autor.
Se requieren Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_sectores_en_cilindros/revision.py | diff - revision_sectores_en_cilindros/revision.log
~~~

Se enumeraron las 216 ternas de cilindros con bases en $\{0,1\}^2$.
Fuera de $\{0,1\}^3$ cada punto de la unión tiene una coordenada al menos dos,
y solo puede usar ese color.
Los conos desde esos puntos no vuelven al cubo.
Esto permite enumerar todas las particiones en el dominio infinito
por las condiciones de cono dentro del cubo, con 1288 particiones en total.
Para cada eje distinguido se verificó que hay una partición con la asignación
exterior propuesta, y para cada asignación exterior admisible se verificó
la existencia del sector máximo descrito.

Se calculó $(1-t)H_C$ por el cubo y las colas disjuntas de los rayos,
y se comparó con los grados de $A$.
Entre los ideales iniciales contenidos en el cubo se encontraron 1149
opciones que cubrían los cruces y estaban en la unión, sumadas entre las ternas.
Se calcularon directamente los primeros ausentes de cada rayo hasta peso tres.
Se verificaron 12 873 descomposiciones de la recurrencia y,
en las cadenas con pureza y grados indicados, 4239 pasos con sus reglas tropicales.
En el ejemplo cíclico se contrastaron la serie y los maximales
para cada peso de uno a diez.
En la segunda vuelta reproduje también el registro del autor.
