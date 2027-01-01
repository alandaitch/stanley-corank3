# Revisión independiente de Particiones planas y ternas de pesos individuales

31 de diciembre de 2026. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [PPLX1 y PPLX2](PARTICIONES_PLANAS.md) en dos vueltas.
No encontré fallas bajo las hipótesis de Polígonos truncados.
No consulté ni el programa ni el registro del autor.

## Primera vuelta

* La proyección incrementa $x_j$ y reduce $x_k$ en la misma cantidad
  al crecer $u_i$. Sus fibras son paralelas a la diagonal positiva.
  La extensión del indicador del ideal conserva la monotonía incluso
  si una coordenada queda por debajo del mínimo y otra supera el máximo.
  Para una fibra genérica con tramo interior en la caja, justo antes de la
  entrada el indicador es uno y justo después de la salida es cero.
  Esto basta por cierre. Si dos puntos de la superficie están en una
  misma fibra y son distintos, hay vecindades en orden estricto.
  Las celdas incidentes de valores opuestos contradicen la monotonía.
* En la proyección de una celda maximal ocupada, las seis aristas de
  contorno de las tres caras corresponden a posiciones con una coordenada
  en su mínimo y otra en su máximo. Para cada par ordenado de posiciones
  se obtiene un lado entero del hexágono. Desaparece solo la estrella
  interior de las caras. Cualquier coincidencia de dos ternas en dos
  índices daría comparabilidad y está excluida.
* Con dos clases no vacías el centro es un paralelogramo. En la dirección
  de la clase vacía los dos lados del centro de esa dirección se reducen
  a puntos. La fórmula (1) sigue dando el orden de contactos del borde.
  En las otras direcciones conserva los intervalos de la cuadrícula.
* Sobre el lado común a la esquina $i$ y el centro, todos los vértices
  de la esquina son cortes de la lista por hipótesis. El corte central
  adicional afecta solo un lado inferior de una pieza en la esquina,
  pues un lado de otra dirección solo podría tocar la recta de apoyo
  en un extremo. En el lado inferior exterior $i$, $x_j$ aumenta
  desde cero hasta $W_k$, sigue hasta $W_k+W_i$ y termina en $n$.
  Las tres listas van en el mismo sentido. En la construcción uniforme
  solo se prescribe un lado en cada llamada recursiva.
* En el árbol, el nodo mínimo de cada pareja está bien definido. En un
  nodo de tres hijos no hay pares repetidos. Una terna transversal no
  afecta los pares internos del hijo. Esto da un sistema lineal de
  rectas, y dos puntos de una base definen una recta que no contiene
  a toda otra base. La cuenta del ejemplo equivale a la recurrencia
  $H(3s)=3H(s)+(3s^2+1)/4$ para $s$ potencia de tres y $H(1)=0$.
* En §6 comprobé el cambio de perfil al retirar las tres rectas ordinarias
  y agregar la recta de tres puntos. El ejemplo de siete puntos cumple
  las restricciones. La sustitución basta para esos pesos.

Pedí aclarar en §4 el conjunto que se ordena y la unidad de longitud,
y en §5 la elección de los índices de los hijos.

## Segunda vuelta

La nueva versión explicita las dos precisiones. Las cantidades de
anticadenas del §7 concuerdan con las del control independiente y
el número de ensayos allí declarado es $3(20+50+175)+320+2=1057$.
No encontré objeciones adicionales.

## Control independiente

El [programa](revision_particiones_planas/revision.py) enumera todas
las anticadenas en los productos de tamaños $(2,2,2)$, $(2,2,3)$,
$(2,3,3)$, $(2,3,4)$ y $(3,3,3)$, una elección de pesos y clases
por anticadena. Alterna hojas, árboles binarios y árboles con ternas.
Incluye los árboles completos de nueve y veintisiete puntos.
Obtiene las piezas por sus extremos coordenados. Comprueba que
no se cortan sus interiores y que las áreas suman el área del triángulo.
Verifica la regla de contacto comparando vértices por niveles,
y controla la admisibilidad de los tres órdenes en cada nodo interno.

Para calcular el vector $h$ del dual cuenta subconjuntos de cada
tamaño por su clausura en la geometría de rango tres, añadiendo
sucesivamente cada clase paralela con sus multiplicidades binomiales.
Los complementos de los subconjuntos de rango tres son exactamente
los independientes del dual. Aplica el cambio de base habitual de
$f$ a $h$ y compara todos los coeficientes con los grados de los
divisores explícitos de los monomios interiores.
El control incluyó 1 717 ensayos y 37 475 sitios. No hubo
discrepancias. Este control es finito y auxiliar.

El [registro](revision_particiones_planas/revision.log) se reproduce
desde la carpeta de la nota con Python 3.10 o posterior y las
aserciones activas.

~~~sh
python3 -B revision_particiones_planas/revision.py | diff - revision_particiones_planas/revision.log
~~~
