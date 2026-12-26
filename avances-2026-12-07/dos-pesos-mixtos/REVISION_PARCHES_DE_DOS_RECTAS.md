# Revisión independiente de los parches para dos rectas exteriores

26 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Parches para dos rectas exteriores de la misma masa](PARCHES_DE_DOS_RECTAS.md) en dos vueltas.
Escribí mi control antes de consultar el programa y el registro del autor.

## 1. Argumentos a mano

**Edades.**
Hasta grado $l-3$ el polinomio de rango dos tiene coeficientes $1,2,\ldots,l-2$ porque cada peso es a lo sumo dos.
El grado $l-2$ resta exactamente la cantidad de dobles.
Al invertir se obtiene la edad cero igual a $n-1$ y las demás edades de (2).
Para $l=2$ el perfil mínimo formal es vacío y la exterior real aporta una unidad de edad cero.
La suma de productos de pesos en las parejas de cada exterior coincide con el área del perfil.
Los pares de rayos diferentes agotan el tablero.

**Parches.**
Al duplicar el rectángulo, cada marca original se conserva en la esquina noreste del bloque correspondiente.
Desde cualquier celda de un bloque se accede exactamente a las marcas originarias de bloques dominantes.
El polinomio pasa de $B(t)$ a $(1+t)^2B(t^2)$.
En el caso par las dimensiones duplicadas son $l-2,l$.
En el impar son $l-1,l-1$ y se necesita cambiar a cero la edad del origen.
Ningún otro punto alcanza el origen.
La cuenta de las edades y la cota uno en los bordes de salida valen incluso para $l=3$.
El exceso de marcas de un cuadrado suelto con $l\ge4$ es la diferencia de su área y $A(l)$, dado que las edades positivas ya coinciden.
Los bordes de salida impiden que una marca de otra pieza reduzca una distancia interna.

**Estimación de borde.**
Verifiqué la cota con los máximos efectivos de anchura $X$ y altura $Y$.
Hay además una forma directa de contabilizar la pérdida.
Desde la última fila de cada franja completa de altura $h$, tome el bloque de las siguientes $h'$ filas contando esa última y sin exceder el tablero.
Aquí $h'$ es la altura de la próxima franja.
El ancho de cada fila de ese bloque es a lo sumo el ancho ocupado en la franja actual más $X-1$.
En efecto, el primer rectángulo pendiente no cupo en el ancho de la fila superior.
Los rectángulos colocados en la franja tienen altura al menos $h'$, así que su área cubre en la cuenta el ancho ocupado de todo el bloque.
Esto sirve incluso si la franja quedó vacía.
Los bloques son consecutivos y, si se agotó la altura con piezas pendientes, solo faltan al comienzo a lo sumo $Y-1$ filas.
Resulta una pérdida total a lo sumo $(Y-1)W+(X-1)H$.

**Aplicaciones.**
Para el primero de los dos criterios del §5, $Q\ge U/K$ y la hipótesis dan $Q\ge3KD$.
La desigualdad $K^2\le D/6$ basta para absorber el coste adicional de a lo sumo $K$ exteriores sueltas.
En la cuadrícula del segundo ejemplo, entre los unitarios de dos filas hay a lo sumo $K-2$ parejas con columna común.
Quedan al menos $(K-2)(K-3)$ exteriores ordinarias por par de filas.
La cota de la nota para $K\ge5$ es mínima en cinco al dividir por $K^2$.
La comparación final se cumple ya para $m=18$ y su margen aumenta desde allí.

## 2. Control independiente

El [programa propio](revision_parches_de_dos_rectas/control.py) produjo este [registro](revision_parches_de_dos_rectas/control.log).
Verifiqué las 176 piezas de masas tres a noventa contra perfiles calculados por divisibilidad en la escalera de rango dos.
Usé la orientación horizontal del lado largo en los parches pares.

Para el empaquetado recorrí todos los tableros inferiores no vacíos de anchura y altura a lo sumo seis.
Probé cada par $1\le X,Y\le3$.
Calculé el área mínima que se puede haber colocado cuando falta el primer rectángulo de una nueva franja.
Para ello, con primera pieza $w$ por $h$ en una franja de capacidad horizontal $c\ge w$, ensayé como primera pieza siguiente cada ancho $a$ y altura $b\le h$ permitidos.
Antes de rechazarla se deben ocupar al menos $\max(0,c-a+1-w)$ unidades adicionales de ancho, de altura no menor que $b$.
Esta cota se consigue con piezas intermedias de anchura uno y altura $b$.
La recurrencia cubre también el fallo inmediato por ancho o por altura.
Se comprobó la garantía en las 8307 consultas, con igualdad en 1595.

Generé las cuadrículas de parámetros $(m,K)=(18,5),(19,6),(20,7),(21,8),(18,11)$.
En cada caso usé dos disposiciones de los dobles.
Los concentré en la primera columna o elegí la columna de índice $i^2+i+1$ módulo $K-1$ para la fila $i$, numerando desde cero.
Luego de colocar las piezas, recalculé las distancias sobre todo el tablero y comparé la serie con la suma de perfiles.
A partir de las alturas de las columnas del ideal comprobé el numerador contra la fórmula de incidencias para pesos del centro $1,3,2D$.

## 3. Segunda lectura

Confirmé la formulación con $X,Y$ efectivos, los dos casos del §5 y la descripción del control del autor.
Revisé su programa y reproduje ambos registros sin diferencias.
No encontré objeciones pendientes.
