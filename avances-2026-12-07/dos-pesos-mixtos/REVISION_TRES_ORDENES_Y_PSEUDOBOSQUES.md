# Revisión de Tres órdenes acíclicos y pseudobosques con pesos libres

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

Dos lecturas de [Tres órdenes](TRES_ORDENES_Y_PSEUDOBOSQUES.md), incluido
el §6.1. No encontré una brecha en el argumento a mano.

## 1. Núcleo y caras

Verifiqué la hipótesis del [teorema 4.2 de Ardila y Ceballos](https://arxiv.org/pdf/1111.2966#page=9).
El recorrido de los tres lados se hace en un sentido cíclico. Invertir a
la vez todos los recorridos tampoco altera la prohibición relativa de pares.
La teselación proporciona un triángulo por color y lados opuestos de
igual color en cada rombo. La suma de vectores reescalados sobre cualquier
ciclo es cero por la descomposición en contornos de caras. Los índices
suman el índice del borde y todas las orientaciones se conservan.
Un contacto adicional en una arista o vértice contradice la cobertura
angular local junto con la disjunción interior. La comparación de áreas
vale para todo el ortante positivo con la misma teselación de partida.

Para un rombo, los dos segmentos independientes se orientan desde su
índice de coordenada común hacia los otros dos. En esas otras coordenadas
los intervalos tienen largos $a_i,a_j$. Así $M=a_i+a_j$ y los recortes
positivos tienen esas mismas dos longitudes en orden inverso. Es aplicable
[Polígonos truncados](POLIGONOS_TRUNCADOS.md), §1, y la suma de perfiles
reproduce el uniforme. Al ir hacia $z=0$ desde un vértice interior siempre
hay una arista con incremento negativo de $z$ por la cobertura angular.
Ninguna de las otras coordenadas disminuye, de modo que se llega a un
corte propio y se domina la caja proyectada.

## 2. Postorden y traslados

Al quitar la arista de cierre y enraizar en $v_m$, el mayor hijo directo
funciona como pivote incluso en la raíz, donde el hijo adicional $h$
satisface $w(h)\le w(v_{m-1})$. Al abrir la pareja de $h$ en la fila
siguiente a la de $v_2$ podemos elegir su orden interno. Las operaciones
de otras ramas en ese hueco solo desplazan una letra pendiente dentro
del mismo hueco.

En el caso de hoja, $c_j\le c_1$ permite insertar el pivote antes de
la posición vieja de $h$. Todo corte afectado por su traslado recibe
$w(v_j)-w(h)$, no negativo. En el caso de progenitor los demás hijos que
se pagan provienen de aristas salientes. Sus tramos quedan antes de $c_j$
o después de $B$. Incluso si un tramo empieza en el primer hueco a la
derecha de $B$, la nueva $h$ se puede dejar antes del tramo.
Con cierre en ese mismo paso, la comparación inmediatamente antes de $B$
usa el comienzo de la pareja cerrada. El argumento reflejado se obtiene
restando los cortes de la masa de cada palabra.

Tras agregar una losa, poner su letra en el extremo adecuado de cada
lista aún sin usar alcanza tanto el traslado de los sitios previos como
los sitios de la losa. Al cambiar de componente no hay fusiones con esas
letras. Comprobé los quince pares del ejemplo de seis colores y los seis
pares extremos de las listas del §6.1. En el corolario el peso mínimo en
el ciclo garantiza la comparación en la raíz y el color final fuerza
el hueco requerido sin traslado. La convención de ideal vacío antes
de alcanzar rango tres coincide con [Bosques](POSTORDEN_BOSQUES.md), §4.

## 3. Comprobación independiente

Escribí [prueba.py](revision_tres_ordenes_y_pseudobosques/prueba.py) antes
de consultar el programa del autor. Para los núcleos de cuatro y seis colores
busqué asignaciones a ejes por la precedencia de todas las letras de un
eje frente al siguiente en el orden correspondiente. Elegí familias de
asignaciones probando los coeficientes para cuatro listas de pesos.
La de seis colores usada en este control difiere de la del autor.

El programa calcula las particiones reales, comprueba las ventanas,
pega las tres caras y verifica los coeficientes por columnas del ideal
frente al numerador obtenido reemplazando tres parejas por cada terna.
Ensayé la familia de 306 puntos con masas 306 y 612, y 300 ejemplos
aleatorios con árboles, para un total de 637 componentes, 336 114 ventanas
y 335 463 sitios. Se incluyeron 128 traslados hacia una hoja, 194 hacia
un progenitor y los casos del §6.1 sin traslado. No hubo diferencias.

Se reproduce el [registro](revision_tres_ordenes_y_pseudobosques/prueba.log)
con `python3 -B prueba.py` en esa carpeta. Después leí y ejecuté el
programa del autor, también con coincidencia de su registro. Los controles
son auxiliares y no se usan como pruebas de existencia general.
