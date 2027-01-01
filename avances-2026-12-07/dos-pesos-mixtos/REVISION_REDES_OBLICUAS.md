# Revisión de las redes oblicuas y el defecto cuadrático

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Redes oblicuas](REDES_OBLICUAS.md) y su programa en dos vueltas.
Escribí el programa propio antes de leer el del autor.
Las dos precisiones que propuse en la primera lectura ya figuran en la segunda.
No detecté problemas pendientes.

## 1. Los filtros de uno y dos ejes

Intersectar la partición con la región convexa que domina al umbral no requiere añadir los puntos de intersección con las rectas de nivel.
Se conserva directamente el subcomplejo inducido por los vértices admitidos.
Un ciclo simple de su grafo encierra solo caras cuyos vértices se admiten, por convexidad de la región.
Así no queda ninguna región interior sin llenar dentro de ese ciclo.
También para componentes aisladas o un filtro vacío se obtiene como característica absoluta el número de componentes.

Con un único umbral positivo, el borde admitido contiene la esquina alta y forma un solo camino.
En un vértice interior puede faltar una arista de crecimiento estricto.
Por ejemplo en $T_5$ tome el sitio $(2,1,2)$ con segmentos a $(2,0,3),(2,3,0),(0,1,4)$.
En la primera coordenada se llega al borde sin crecer.
La formulación final pide una ruta sin bajar, que siempre existe.
Si no se crece inmediatamente, la convexidad de las caras exige dos aristas opuestas al mismo nivel.
La cadena recta termina en el borde o en un sitio desde el cual se crece.
La finitud impide prolongar indefinidamente estos aumentos.

Para dos umbrales positivos el borde admitido se restringe a un segmento del lado restante, acaso vacío o reducido a un punto.
Los vértices consecutivos sobre él quedan unidos.
Si hay componente que toca ese borde es única y su contribución a la característica relativa se cancela.
Los pesos $2s-1$ en cada coordenada cuentan exactamente los cuadrados, y las sumas sin peso en pares de coordenadas dan los productos cruzados.
La condición $\chi(0)=1$ y el primer momento eliminan los términos constantes y lineales al pasar a masas.
El factor de dos de (5) es el requerido.
Cuando falta un descenso se obtiene un sitio aislado en el filtro de las otras dos coordenadas de ese sitio, lo que da necesidad.
La suficiencia se verifica siguiendo el descenso de la coordenada restante.

## 2. Los caminos de tres ejes y la serie

Para dos sitios distintos siempre es posible que el segundo supere al primero en una sola coordenada, intercambiándolos si hace falta.
El arco por los otros dos descensos deja del lado de la esquina alta el rectángulo abierto descrito en el §3.
Aunque uno de los dos umbrales de comparación sea igualdad, el segundo sitio queda en la clausura de ese lado.
Su camino hacia el lado opuesto debe encontrar el arco.
Si el encuentro se prolonga por un segmento común, el primer punto sigue siendo un vértice, pues se dividieron los segmentos en todos los vértices contenidos.
Los dos tramos hasta el encuentro permanecen por encima del mínimo coordenado de la pareja.
Esto prueba la conexidad pedida sin exigir ángulos estrictos.

En (4) cada indicadora cambia por diferencia mixta en un único punto.
Del ideal de orden se parte con exponente trasladado por $(1,1,1)$, de donde sale el factor $\prod_i(X_i-1)$.
Reordenar da el signo correcto ante las caras en el §4.
La especialización permite leer el segundo momento usando el operador de Euler dos veces en uno.
En particular la implicación inversa no se apoya en una condición extra de contacto.
Si no hay sitios interiores se tiene el ideal vacío y las mismas identidades valen.

## 3. La elección de vecinos

El otro extremo de un segmento de descenso está en la frontera o en el primer nivel óptimo.
Ningún sitio puede quedar en el interior relativo.
Dos segmentos con extremo común que compartan interior relativo se superponen y deben coincidir.
Pedí hacer explícito este caso antes del argumento de los dos ejes de descenso, donde se usa que $q\ne v$.
Quedó incluido.

Con cuatro extremos distintos y una intersección interior, para un mismo eje de descenso cualquier sitio terminal serviría a ambos orígenes.
El desempate común es indispensable en ese argumento.
Si solo hay salidas a la frontera, la elección cíclica las hace paralelas.
Si los ejes de descenso son diferentes, al ordenar los orígenes por la coordenada restante se obtiene el candidato mejor para el primer origen, tal como en el §5.
Los tres caminos que parten de un sitio solo lo tienen a él en común.
Al suprimir un vértice queda un camino al contorno para cada sitio restante, y el contorno sigue conexo.
Las regiones tienen frontera simple y sus ángulos interiores son a lo sumo llanos por las tres direcciones elegidas.
Por tanto la partición obtenida es convexa.
El teorema equivale a pedir el perfil (3) y no aporta una construcción de éste para toda geometría ponderada.

## 4. Comprobaciones

El [control independiente](revision_redes_oblicuas/redes.py) y el [registro](revision_redes_oblicuas/redes.log) usan Python 3.10 o posterior.
Enumeré los 33 866 conjuntos de sitios desde $n=3$ hasta $n=7$ y 200 muestras adicionales en $n=8,11$.
Para los segmentos de la red mínima se comprueban directamente los cruces y las superposiciones por determinantes enteros.
Se recuperan las caras por recorrido angular, con control de giros por determinantes, área, unicidad exterior y cantidad de caras.
Se verifica la serie por divisores y, salvo en $n=7$, también la identidad multigraduada.

Además se generaron 480 triangulaciones en tamaños $4,7,10,12$ agregando puntos en caras o en lados.
En cada una se cuentan por separado las componentes sin borde para cada par de umbrales.
Se comprobaron ambos momentos, (5), la equivalencia con los descensos y la serie en caso de igualdad.
Hubo 44 igualdades y 436 defectos positivos.
Se incluye el ejemplo llano del §1 de esta revisión.

En la segunda vuelta leí el [control del autor](control_redes_oblicuas.py) y su [registro](redes_oblicuas.log).
La partición por cortes conserva en cada paso todos los puntos de red incidentes en el contorno de una pieza y al final mantiene los que son esquinas de alguna cara.
El control usa incidencia en el contorno para separar las aristas descontadas, cuenta componentes por recorridos y contrasta la identidad multigraduada con el ideal generado por los sitios.
Las cantidades informadas son correctas.
Reproduje los dos registros sin diferencias.
