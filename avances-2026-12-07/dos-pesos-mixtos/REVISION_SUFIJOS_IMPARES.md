# Revisión independiente de Sufijos impares

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [SFIM1](SUFIJOS_IMPARES.md) con los resultados candidatos
que invoca, incluida la corrección de PIQ. Escribí y ejecuté los
controles propios antes de leer los de la prueba. No encontré
objeciones.

* Para (2), las transversales por distintos unitarios de la
  recta máxima no repiten ninguna pareja exterior. Verifiqué
  las tres cotas y la deducción de (3) con la paridad de $k$.
  En particular si $k=2$ y $u=11$ la cota $E>-6$ se mejora
  en la expresión de $D$ por $4\Delta=4$.
* Para el corte par, las contribuciones a $R$ y las de $C$
  vienen de rectas distintas. Con $z\ge5$ se puede sustituir
  $zd\le2(U-C)+k+m_0$ y $2C\ge t'(z+1)-z+1$. Se obtiene
  la cota del §2 descartando $(2z-2)m_0$. Con $z=3$,
  $C\ge3t'-4$ y $t'\ge8$ dan la cota por paridad. Para
  $c\ge18$ basta la sustitución inicial pues $z\ge3$.
* En el §3 el nuevo orden preserva el multiconjunto y las
  paridades de las alturas necesarias. Si no hay corte par
  y $\Delta=0$, adelantar dos unos evita comenzar por un
  paquete después de un camino que terminaba en dos.
  Para $w=17,19$ y $t\le4$, el exceso dos en el recuento
  de parejas obliga a la única recta con dos unitarios.
  Para $t=5$ los tamaños cuatro o más agotarían la holgura
  de dos entre las dos cuentas de pares. Con $w=17$ se
  fuerzan quince grupos de tamaño dos, que junto a la
  recta de los cinco unitarios dan $k\ge16$.
* Las cuatro reglas de disponibilidad del §4 cubren los
  contactos necesarios. En la transición del prefijo a la
  primera pieza de tipo I verifiqué directamente las edades
  de las filas dos, tres, seis y siete. El adelanto de la
  base cero al salir de la última pieza usa la segunda regla.
  Al reservar los dominós junto a las bases de altura tres
  no hay conflicto con sueltas de desniveles, por la paridad
  de sus filas. Si se requiere la pieza II se llega a ella
  con cinco o menos copias de $\alpha$ y (6) asegura el área.
* En el §5 las alturas anteriores a la última pareja del
  prefijo son pares sin desnivel y permiten todas las bases.
  Multiplicar la capacidad por doce cubre su área desde los
  mínimos catorce y dieciséis respectivos. Para (7) el
  margen once se absorbe por integralidad. En el sufijo,
  la última altura común cero elimina un redondeo y solo
  hay una caída posible del indicador. El costo duplicado
  de estos dos conceptos es a lo sumo $3w-3$.
  Sustituí (8) en las cotas para (6), (7) y $T\ge5$.
  Con $c\ge18$ se tiene $V\le3(w-c)/2$ por la cota de $B_0$.
  Para $w\ge111$ la comparación final entre la cuadrática y
  la recta vale desde el primer ancho y la diferencia crece.

El [control racional](revision_sufijos_impares/prueba.py),
adaptado de mi control de PIQ, verifica 30 certificados mediante
fracciones exactas, con 3 191 comparaciones y 371 comprobaciones
de pendientes. El [barrido](revision_sufijos_impares/prueba.cpp)
genera los cortes positivos pares y deduce la cantidad de
paquetes del espacio libre. Recorre 27 671 comparaciones
de área y 5 072 408 sufijos. En 51 182 952 pares de parámetros
quedan 11 161 610 verificaciones de posiciones.

## Segunda vuelta

Leí la implementación de la prueba. Contrasté los extremos de los
bucles, el tratamiento del último par, la transición entre los
dos tramos y los límites para $J-h$. Reproduje ambos registros.
No encontré discrepancias ni objeciones adicionales.

El [registro independiente](revision_sufijos_impares/prueba.log)
se reproduce desde la subcarpeta de esta revisión con aserciones
activas y la tabla de la nota en la carpeta superior.

~~~sh
c++ -O3 -std=c++17 prueba.cpp -o prueba
{ python3 -B prueba.py ../racionales_sufijos_impares.txt && ./prueba ; } | diff - prueba.log
~~~
