# Revisión de los triángulos y las familias maximales en planos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente por IA. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. Primera vuelta

Resultado favorable a [TPLNX1](TRIANGULOS_EN_PLANOS.md).
Usé las definiciones de [FTUPX](FIBRAS_DE_TIPOS.md) y
[DSUPX](DEFECTO_SUPERMODULAR.md) y la clasificación del §1 de
[Colores con puntos borrados](COLORES_CON_PUNTOS_BORRADOS.md) en el caso
sin borrados. En la segunda forma las dos clases colineales ocupan toda
la recta porque un punto del tercer color en ella daría los tres colores.

* La cota de tamaños tiene en cuenta el solapamiento exacto de ambas
  formas. Cada una admite $3q$ tamaños ordenados, pues tiene un índice
  distinguido y $q$ elecciones para uno de los otros dos tamaños.
  Para que coincidan las formas se necesitan una clase de tamaño uno y
  otra de tamaño $q^2$, dejando $q$ puntos. Si dos coloraciones distintas
  tuvieran el mismo tamaño por color, las flechas no triviales formarían
  un grafo equilibrado no vacío, incompatible con la aciclicidad.
* Las ternas del §2 son simultáneamente de tres colores. En el caso de
  un punto sobre una recta se puede completar por otro rayo porque los
  dos colores fuera del punto tienen rayos no vacíos. La compatibilidad
  fija los colores en toda terna de este tipo. Se sigue que cada clase
  unitaria está fija en la familia completa. Para dos rectas de la misma
  forma con el mismo índice, el punto de la terna que está en la primera
  y fuera de la segunda tendría que llevar el color del índice y a la
  vez evitarlo. Para índices distintos el color en su intersección es
  forzosamente el tercero.
* En las cadenas de un índice, tanto las coloraciones de recta como las
  de punto, leídas sobre la recta opuesta si existe, se comparan con
  dos colores. Dos diferencias no vacías en sentidos opuestos darían un
  ciclo de longitud dos. Se justifican por ello las elecciones de
  mínimos no vacíos del §4.
* Pedí precisar el caso del §4 con una sola coloración de punto en el
  sentido de un solo índice de punto presente, sin las rectas de los
  otros dos índices respecto del color buscado. La recta de color
  constante elegida por ese punto debe diferir de la posible recta
  opuesta al color buscado. La razón es que por el §3 llevan distintos
  colores fuera del punto.

## 2. Segunda vuelta

La versión revisada incorpora la precisión. Repasé la elección de
puntos comunes, la compatibilidad de las familias producidas y su
recuento. Los tres puntos elegidos tienen colores fijos y distintos,
luego no son colineales en una familia no vacía. La pertenencia a toda
recta de otro índice ya presente fuerza su identificación con el lado
del triángulo correspondiente. Esto permite extender las cadenas sobre
esos lados por prefijos. Las comparaciones del §5 admiten un orden
lineal de los colores que respeta cada conjunto de cambios. En la
familia completada se recuperan los vértices por las clases unitarias y
las permutaciones por las diferencias de prefijos sucesivos. El tercer
vértice tiene $q^2$ posibilidades después de fijar los dos primeros.
La fórmula de cardinalidad resulta también para $q=2$, sin puntos
interiores por ordenar más allá de uno en cada lado.

Finalmente $h=1-(q^2+q+1)+q(q^2+q+1)=q^3$. El defecto mínimo es positivo
porque $q^3-6(q-1)$ vale dos en orden dos y crece para $q\ge2$.
La conclusión sobre tipos universales usa FTUPX2.
Sin observaciones pendientes para TPLNX1.

## 3. Control propio

Escribí el [programa](revision_triangulos_en_planos/revision.py) sin
consultar el de la nota ni su salida. Recorre las funciones en tres
colores podando en cuanto se ven tres colores en cualquier recta.
Para verificar compatibilidad intersecta las máscaras de los seis
órdenes posibles que permiten cada cambio. Enumera las cliques maximales
por Bron y Kerbosch. Para cada una extrae los únicos tres puntos comunes,
obtiene las cadenas de restricciones que omiten el índice opuesto sobre
cada lado y reconstruye la familia completa. Comprueba además que no se
repita un mismo triángulo con los mismos tres órdenes.

El [registro](revision_triangulos_en_planos/revision.log) da los datos siguientes.

| Orden | Vértices | Aristas | Familias maximales | Tamaño | Triángulos ordenados |
|---|---:|---:|---:|---:|---:|
| 2 | 126 | 1 260 | 168 | 6 | 168 |
| 3 | 780 | 45 630 | 11 232 | 12 | 1 404 |

Después del control propio leí el programa y el registro del autor.
Los resultados coinciden donde se comparan.

~~~sh
cd revision_triangulos_en_planos
python3 -B revision.py | diff - revision.log
~~~
