# Ordenar cualquier emparejamiento bajo una palabra de dos colores

**Lema.** Sean dos colores de pesos $\beta\ge\gamma>0$.
Fijemos cualquier palabra superior de esos colores.
Abajo particionamos la misma población en individuos y parejas de cualquier tipo.
Podemos permutar las partes inferiores con la siguiente propiedad.
Para cada corte superior $x$ existe un corte inferior $d\in[x,x+\beta+\gamma]$.
Incluimos ambos extremos de las dos palabras.
La fila superior puede agrupar arbitrariamente sus átomos consecutivos.

**Prueba.** Refinemos primero arriba hasta obtener todos los cortes individuales.
Sean $t$ las parejas inferiores de colores distintos y $M=\beta+\gamma$.
Retiremos de la palabra superior dos letras adyacentes distintas.
Repetimos $t$ veces y registramos sus posiciones.
Antes de cada extracción siguen presentes ambos colores.
Por tanto, alguna pareja adyacente tiene colores distintos.
Abajo apartamos las $t$ parejas mixtas.

Ordenemos en cada color sus partes inferiores puras.
Sus cortes, medidos en números de letras, difieren uno o dos.
Para cada prefijo de la palabra superior reducida contemos las letras por color.
Redondeemos cada conteo hacia su primer corte inferior mayor o igual.
Al agregar una letra, como máximo un conteo redondeado cambia.
Cuando cambia, agregamos la siguiente parte inferior de ese color.
Resulta un camino creciente que consume precisamente todas las partes.
En cada prefijo, el adelanto suma a lo sumo una unidad de cada color.
Así obtenemos la anchura $M$ solicitada.

Reintegremos las parejas en orden inverso a sus extracciones.
Una pareja se inserta arriba en un antiguo corte $x$.
Busquemos el primer corte inferior $d\ge x$.
Por la propiedad vigente, $d\le x+M$.
Inmediatamente después de $d$, insertamos abajo una parte mixta completa.

Todo corte superior antiguo anterior a $x$ conserva su testigo o puede usar $d$.
En efecto, si su testigo quedaba después de $d$, entonces $d$ está más cerca.
Para un nuevo corte $u\in[x,x+M]$, sirve $d$ si $d\ge u$.
Si $d<u$, sirve $d+M$, pues $0\le d+M-u\le M$.
Cada corte antiguo $u\ge x$ tenía un testigo $v\ge d$, por minimalidad de $d$.
El nuevo corte $u+M$ utiliza entonces $v+M$.
El argumento permite elegir $d$ como extremo y conserva el testigo anterior a la inserción.
La inducción completa la demostración. ∎

**Si faltan parejas mixtas inferiores**, alcanza además la anchura $2\beta-\gamma$.
En la palabra superior vinculemos las apariciones sucesivas de cada color según sus partes inferiores.
Emitamos cada parte $B$ en la primera de sus apariciones.
Emitamos cada parte $C$ en la última de sus apariciones.
Los grupos de cada color son disjuntos y consecutivos en su subsecuencia.
Luego la discrepancia entre el prefijo emitido y el correspondiente superior pertenece a
$$\{0,\beta,-\gamma,\beta-\gamma\}.$$
Si es no negativa, el propio corte emitido basta.
Si vale $-\gamma$, queda alguna parte inferior.
La siguiente tiene masa entre $\gamma$ y $2\beta$.
Tras emitirla tenemos adelanto entre cero y $2\beta-\gamma$. ∎

## Excepcionales de pesos independientes

En la [construcción de frontera libre](FRONTERA_LIBRE_DOS_COLORES.md), los exteriores tienen dos pesos.
Todas sus rectas no ordinarias son triples.
Sin triples con dos excepcionales, cada fila excepcional induce un emparejamiento exterior.
Podemos elegir sus órdenes de atrás hacia adelante.
Primero construimos el último por el teorema de frontera libre.
Luego, el lema coloca cada fila excepcional debajo de la siguiente.
El extremo final de su sección exterior es propio, pues aún queda el siguiente excepcional.
Los individuales excepcionales se colocan al final, en orden inverso de eliminación.

En consecuencia, **basta $\beta+\gamma$ en los pesos excepcionales posteriores al primero**.
El primer peso queda totalmente libre.
Si alguna fila anterior carece de parejas exteriores mixtas, basta también $2\beta-\gamma$ en el siguiente.
Se puede tomar el menor de ambos valores para esa transición.
La misma mejora vale con triples enteramente excepcionales, cuando todos éstos comparten peso.
Su cola interior entonces tiene partes de una o dos unidades iguales.
El criterio anterior asegura el paso entre cualesquiera dos de sus filas. ∎

[Constructor por cancelación e inserción](unir_dos_colores.py) · [Registro](unir_dos_colores.log).
