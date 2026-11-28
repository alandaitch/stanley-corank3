# Alinear varias masas de grupos grandes

Sea B el conjunto de clases unitarias de una matroide de rango tres.
Las demás clases tienen peso al menos u, con u≥2 entero.
Usamos una misma dirección normal durante todas las incorporaciones.

Fijemos G≤2u+1. Exigimos que todo grupo de contracción por un centro pesado pese hasta G.
Aquí el centro se contrae en la matroide completa y se suprimen sus copias.
En una restricción que conserva el centro, los grupos sólo pueden disminuir.
Un grupo se llama grande si su masa supera u+1.

Borramos sucesivamente centros pesados de la restricción actual.
Elegimos el menor par lexicográfico (cantidad de grupos grandes, masa mínima de sus rectas grandes).
La masa de aquella recta incluye el centro. En un empate final elegimos cualquier centro.
Consideramos luego el orden inverso, para todas las incorporaciones.

**Preparación de las filas.** Cada fila ordena sus grupos grandes primero, de mayor a menor.
A cada parte grande g le agrega grupos chicos, inmediatamente detrás, de masa total G−g.
Supongamos que cada fila admite estas reservas mediante grupos distintos.
Los grupos individuales unitarios alcanzan si su cantidad es al menos Σ(G−g).
Los restantes grupos chicos se ordenan libremente, salvo una guarda precisada abajo.

Para dos filas consecutivas de incorporación sean p el centro viejo y q el nuevo.
Si q tiene un grupo grande adicional, buscamos la recta pq.
Sea h su masa restante después de quitar p y q, en esa restricción.
Cuando h≥2, ponemos esa parte primera entre los grupos chicos no reservados de p.
El relleno anterior debe dejarla disponible. Una reserva puramente unitaria siempre la respeta.

**Teorema.** Supongamos que el primer centro admite una semilla apuntada del orden prescrito.
Entonces, con las condiciones anteriores, el h-vector dual tiene un ideal puro.
Por ejemplo, la semilla existe si las exteriores tienen hasta seis clases unitarias.
La semilla se obtiene entonces por el [teorema de paredes prescritas](../geometry/SEIS_EXTERIORES.md).
Si el rango todavía es menor que tres, se comienza cuando alcanza tres.
La primera clase que completa ese rango produce un producto con su intervalo.

**Demostración.** Compare las filas p,q en orden de incorporación.
Al borrar q, sólo uno de los antiguos grupos de p pierde masa: el correspondiente a pq.
La masa no puede crecer. Si era grande, su masa restante vale hasta G−w_q≤u+1.
Por la elección del menor número de grandes, la fila nueva supera en hasta uno a la vieja.

Sean ambas cantidades H′ y H para p y q respectivamente.
En los primeros min(H,H′) bloques las fronteras son iguales, todos de masa G.
Cada corte interno del bloque antiguo está a distancia hasta G−g≤u de su extremo derecho.
Este extremo siempre es corte nuevo. Si fuera impropio, excedería el máximo de la ventana considerada.
En efecto, si la masa antigua es S, el corte viejo es menor que S.
Así su ventana termina antes de S+w_p, la masa total de la fila nueva.

Si H≤H′, después de esos bloques sólo hay grupos nuevos de masa hasta u+1.
Cualquier ventana de ancho w_p≥u alcanza un corte entre ellos.
Si H=H′+1, antes de borrar q las cantidades de grupos grandes de p,q empataban.
Sea g* la masa del grupo de p que se redujo al borrar q.
Su resto tiene masa h=g*−w_q.
Por el desempate, el último grande nuevo g satisface

    w_q+g ≤ w_p+g*,     luego g−h ≤ w_p.

Tras los bloques comunes, cualquier corte antiguo positivo tiene desplazamiento al menos h.
Esto vale por la guarda; para h≤1 vale automáticamente.
Si ese desplazamiento es menor que g, la ventana alcanza la frontera en g.
Después de g quedan sólo rellenos o grupos chicos de masa hasta u+1.
Nuevamente toda ventana alcanza un corte. La frontera inicial común se testifica a sí misma.
Estas desigualdades dan el anidamiento de las escaleras de contracción.
El [pegado](../raiz/MARCAS.md) realiza el polinomio y mantiene ancho normal mínimo u. □

**Variante.** Podemos prescribir una lista común de anchos de bloque L₁,L₂,….
Cada fila usa sólo tantos anchos como grupos grandes tiene.
Puede asignar sus grupos a esos anchos si g≤Lᵢ≤g+u y deja un mínimo último.
El relleno por otros grupos debe respetar la guarda.
Las mismas fronteras siguen alineadas y los cortes internos apuntan al mismo extremo derecho.
En particular, para u=2 y grupos grandes 4,5 se admite ancho común seis.
Pueden completarse los cuatros con doses y los cincos con unidades.

El [ensayo geométrico](excesos_con_unidades.py) reconstruye la semilla mediante distancias enteras.
Luego contrasta las incorporaciones y el polinomio final con las incidencias.
[Registro](excesos_con_unidades.log). El caso de una única masa excesiva figura en [la prueba de seis](../local/MASA_SEIS_COMPLETA.md).
