# Revisión de Reconocer una inserción para todos los pesos a partir del peso uno

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [PUNOX1–2](PESO_UNO.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

Verifiqué el criterio para dos ideales de orden fijados $G\subseteq J$
bajo las hipótesis del §1.

En PUNOX2, el retroceso de una unidad disminuye en uno
la longitud de cada fibra no vacía del ideal de un eje.
Esto incluye la desaparición de la fibra de longitud uno.
La inclusión de todos los retrocesos en $G$
obliga a que cada punto de $\Delta$ sea la punta de algún rayo elegido.
Así la suma de los cardinales de las proyecciones es al menos $|\Delta|$.
También es la pendiente de crecimiento del cardinal total
porque los cruces de distintos ejes están acotados con independencia del peso.
La igualdad de series da por tanto la igualdad de cardinales de la condición 2.

Al haber igualdad, cada punta pertenece a $\Delta$ y aparece una sola vez.
Si el segmento de retroceso en un rayo elegido fuese menor que el de $G$,
su punta pertenecería a $G$.
Si hubiese otro punto de $\Delta$ más arriba,
pertenecería a otro ideal de eje.
Por divisibilidad ese ideal también contendría la punta anterior,
que quedaría contada dos veces.
Así los segmentos de $G$ y del retroceso coinciden
en cada rayo elegido, y se obtiene la condición 3.
La recíproca hacia la condición 2 usa nuevamente que las puntas cubren $\Delta$.

Para pasar de la condición 3 a las series,
un punto mínimo de dos cilindros fuera de $G$
sería el primer ausente en ambos rayos.
Eso repetiría una punta.
Por tanto las prolongaciones no se cruzan fuera de $G$
y suman exactamente las contribuciones de (2).
La unión de los retrocesos cubre $G$ porque cada punto suyo
pertenece a alguna caja inicial sin ser punta.
El argumento de PUNOX2 vale en cualquier cantidad de variables indicada.

En PUNOX1 los ideales de bases de rayos admisibles
dan los cilindros de [SCINX1](SECTORES_EN_CILINDROS.md).
La prueba individual equivale a que su unión cubra los maximales de $J$.
Si $q\in\Delta$ está en un rayo elegido en dirección $i$ por el maximal $a$,
se cumple $\pi_iq\le\pi_i a$.
El retroceso impide $q_i<a_i$.
Toda la parte de ese cono pertenece al color de $a$,
así que $q$ no puede ser contado desde dos ejes.
Esto prueba la suficiencia por PUNOX2.
La necesidad también se obtiene allí.

Para la pila comprobé la firma en los maximales de $G$.
El avance en el color propio da un maximal de $J$
y conserva el color.
Una infracción de la regla de la recta haría que el adicional pudiera
retroceder a un maximal de $G$ todavía del mismo color,
de modo que ya sería una imagen.
En las repeticiones consecutivas se trasladan los mismos maximales.
Véanse las reglas de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1.

## Segunda lectura y controles

La versión final explicita la condición 3 al excluir los cruces exteriores
y el posible origen axial cero.
Revisé también la construcción del §5.
Los rectángulos conservan las alturas de ambos ideales.
El desempate del segundo color permite $Q(x')=P(y)$,
pero se sigue exigiendo $Q(x')>z$.
El ensayo del menor $x'$ admisible funciona por monotonía,
al igual que el ensayo de la menor ordenada para el primer color.
Las tablas tienen tamaño cuadrático y las búsquedas directas
respetan la cota cúbica de operaciones.

Preparé dos controles propios antes de leer el programa del autor.

* [Enumeración de ejes](revision_peso_uno/revision.py) y
  [registro](revision_peso_uno/revision.log).
  Enumeré todas las elecciones con retroceso permitido
  en dos variables para $d=2,3$,
  en tres para $d=0,1$ y en cuatro para $d=0$.
  Comparé las dos condiciones de rayos con las series
  de los pesos desde dos hasta $d+4$.
  En tres variables, para $d=0,1$,
  hay 7 y 363 pares anidados, respectivamente.
  Pasan el criterio individual 7 y 188.
* [Dos capas](revision_peso_uno/capas.py) y
  [registro](revision_peso_uno/capas.log).
  En tres variables para $d=2$ recorrí los 45011 pares anidados.
  Pasaron el criterio individual 5825.
  En cada uno busqué directamente una asignación de colores en los maximales
  de ambas capas con conos disjuntos entre colores.
  La encontré en todos.
  Comprobé los movimientos, la regla de la recta en 9731 adicionales
  y la serie de cada una de las tres prolongaciones siguientes.

Los resultados comunes coinciden con el registro del autor.
No repetí el recorrido de todas las listas de ejes para $d=2$.
Revisión favorable. Los controles no sustituyen las pruebas.
