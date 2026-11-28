# Compatibilidad universal de columnas hasta altura nueve

Cada columna prescribe una partición de la misma altura $k$, en partes de hasta cuatro.
Cada parte de longitud $j$ debe aportar una celda por distancia $0,\ldots,j-1$.
La distancia cuenta pasos hacia el norte o el este hasta una celda marcada.
Todas las celdas superiores deben estar marcadas.

**Proposición.** Para $k\in\{1,2,3,4,5,6,8,9\}$ existe tal placa para cualquier cantidad de columnas.

**Certificados nativos.** Un orden interno de una partición da las marcas en sus sumas parciales.
La última suma marca la cima.
Las distancias verticales resultantes dan exactamente los aportes de la partición.

Sean $L$ las alturas marcadas a izquierda y $D$ las alturas marcadas a derecha.
Si cada $d\in D$ tiene $d$ o $d+1$ en $L$, no hay atajos.
En efecto, la distancia vertical izquierda nunca supera la derecha más uno.
Tampoco supera uno más la distancia vertical en la celda al norte.
El límite inferior por caminos coincide así con el superior vertical.

Para cada $k\le8$ de la lista certificamos una secuencia de todas sus particiones.
Toda pareja en ese orden cumple la propiedad anterior.
Podemos así quitar columnas de tipos ausentes y duplicar cada una según la multiplicidad solicitada.
Las [tablas íntegras](placas_ordenes_verticales.log) requieren hasta quince tipos distintos.

**La costura de nueve.** Llamemos $A=(3,3,3)$ y $B=(1,4,4)$.
Al faltar cualquiera, una tabla universal de los diecisiete tipos restantes aplica directamente.
Cuando están ambas, reservamos una copia de cada una.
Estas dos columnas forman un bloque con marcas izquierdas $(7,8,9)$ y derechas $(3,6,9)$.
Las cifras empiezan en uno en la base.
Las distancias desde abajo son $(3,2,1,3,2,1,0,0,0)$ a izquierda y $(2,1,0,2,1,0,2,1,0)$ a derecha.
En total resultan seis ceros, cinco unos, cinco doses y dos treses.
Es exactamente el perfil conjunto de $A,B$.

La [tercera tabla](placa_nueve.json) coloca cada tipo restante a un lado del bloque.
Cada pareja del mismo lado conserva sus distancias nativas.
También conservan distancias cada posible vecino izquierdo y cada posible vecino derecho del bloque.
Estas verificaciones locales bastan para cualquier combinación simultánea.
En efecto, los valores propuestos satisfacen la recurrencia
$$D(x,y)=1+\min(D(x+1,y),D(x,y+1))$$
fuera de las marcas, con valor cero en las marcas e infinito fuera del tablero.
En las dos fronteras aplicamos las verificaciones locales.
Los lados vacíos de la tabla dan bordes expuestos válidos.
Queda probada la proposición. □

El [lector directo](verifica_ordenes_placas.py) enumera todas las particiones desde cero.
Compara distancias a todas las marcas dominantes en 530 parejas ordinarias.
Comprueba separadamente ambas caras del bloque y el inventario. [Registro](verifica_ordenes_placas.log).
Para regenerar las tablas usamos [órdenes verticales](placas_ordenes_verticales.py) y [búsqueda de puentes](placa_nueve.py).
La lectura posterior requiere exclusivamente la biblioteca estándar de Python.

## Reducción de alturas

Por encima de 38, toda partición tiene doce como subsuma.
En caso contrario sus cantidades de partes estarían acotadas por $11,5,3,2$ respectivamente.
La altura sería entonces hasta $11+10+9+8=38$.
Para las alturas menores, el [control entero](rev_placas_cuatro.py) intersecta todos los conjuntos de subsumas propias.
Sólo quedan las alturas $1,2,3,4,5,6,8,9,12$. [Registro](rev_placas_cuatro.log).

Cada subsuma común divide todas las columnas en dos subproblemas de altura inferior.
Las marcas superiores de la banda inferior preservan sus distancias tras el pegado.
El paso restante de doce tiene un [control distinto](rev_puente_doce.py), con 648 perfiles. [Registro](rev_puente_doce.log).
Con el [argumento del cilindro](../local/CILINDRO_DE_UN_RAYO.md) resulta una clase nueva de centros libres.
