# Un centro libre sobre un núcleo de dos pesos

**Teorema.** Todas las rectas no ordinarias de una simplificación de rango tres son triples.
Fuera de un punto $p$, hay a lo sumo dos multiplicidades, arbitrarias.
La multiplicidad de $p$ también es arbitraria.
Entonces el dual tiene una O-sucesión pura.

**Extensión.** Sean $H$ varias clases excepcionales, con pesos independientes.
Supongamos que ninguna triple contiene dos excepcionales.
Sea $\beta$ la mayor masa no excepcional.
Pueden elegirse arbitrariamente todos los pesos excepcionales desde $2\beta$, salvo uno completamente libre.
También en este caso el dual tiene una O-sucesión pura.

La [pila de dos colores](MODULOS_DOS_COLORES.md) ya realiza el núcleo, con pesos $\beta\ge\gamma$.
Aquí hacemos compatible una contracción arbitraria con su primera fila.
No imponemos condiciones sobre qué triples del núcleo tocan los dos colores.

## Una frontera libre

La partición inferior agrupa $k$ unidades $B$ y $m$ unidades $C$.
Sus grupos son individuos o parejas de cualquier tipo.
La fila superior es la canónica de los módulos, con $k-1$ unidades $B$ y $m$ unidades $C$.
Buscamos un orden inferior cuyos cortes cubran todas las ventanas superiores de anchura $\beta$.

Consideremos los módulos completos superiores, de dos unidades por color.
Hay suficientes unidades inferiores para asignar un módulo por cada uno.
Usamos módulos inferiores de la misma receta canónica, reservando su orientación.
En efecto, la población inferior tiene una unidad adicional $B$.
Por tanto su longitud modular inicial es al menos la superior.
Fijemos un módulo superior y su módulo inferior asignado.

- Si ambos contienen dos grupos mixtos, sus cortes coinciden.
- Si sólo el inferior contiene dos grupos mixtos, funciona el módulo superior habitual $CC,BB$.
- Si ninguno contiene grupos mixtos, ambos se orientan $CC,BB$.
- Si sólo el superior contiene grupos mixtos, ponemos primero los dos $B$ inferiores.
  Su corte $2\beta$ pertenece a $[\beta+\gamma,2\beta+\gamma]$.
  El final $2(\beta+\gamma)$ coincide en ambas filas.

Los primeros tres casos son las inclusiones locales ya verificadas en la pila anterior.
Ningún paso divide las parejas efectivas.
Así se pueden suprimir todos esos módulos y resolver el segmento restante.
Al reincorporarlos, todas las comparaciones restantes reciben traslaciones iguales.

Denotemos nuevamente las poblaciones inferiores residuales por $k,m$.
La definición de $r$ en la fila superior implica $\min(k-1,m)\le2$.
La cola superior coincide exactamente con la receta para esas poblaciones pequeñas.
Los grupos inferiores residuales pueden permutarse libremente.

## Colas grandes

Si un color supera trece unidades, el otro tiene como máximo tres.
Retiramos dos unidades del color abundante simultáneamente de ambas listas de poblaciones.
Abajo se puede quitar una pareja pura, o bien dos individuos.
Siempre existen, pues a lo sumo tres unidades abundantes pertenecen a grupos mixtos.
Arriba quitamos también una pareja pura o dos individuos puros, conservando los cortes tempranos.
Con abundancia de $C$, la cola final consiste en individuos, luego parejas puras de $C$.
Quitamos la última pareja disponible, o dos individuos finales si faltan parejas.
Con abundancia de $B$ se agotan todos los $C$ antes de la cola final de $B$.
Esa cola tiene parejas, seguidas por individuos.
Quitamos dos individuos finales, o la última pareja disponible dejando el posible individuo sobrante.
La selección inicial de hasta dos unidades de $C$ no cambia en estos borrados:
cuando $C$ abunda, únicamente borramos de la cola final.
La prioridad de parejas o individuos en la selección inicial queda satisfecha con los grupos conservados.

Repetimos hasta que la cantidad abundante inferior sea doce o trece.
Para esos dos valores el cálculo finito exige cuatro unidades abundantes puras finales abajo.
Resuelta esa instancia, añadimos al final inferior todos los grupos previamente retirados.
Esto deja intactos los cortes inferiores encontrados y mantiene la cola final monocromática.

Examinemos los nuevos cortes superiores.
En la cola de $C$, todos aparecen desde el final superior reducido.
En la de $B$ pueden aparecer una unidad antes, por el individuo final conservado.
En ambos casos ocurren con al menos $n_0-2$ unidades abundantes ya usadas.
Aquí $n_0$ es la población abundante **inferior** reducida.
El posible desfase de una unidad entre poblaciones explica el término dos.
La cola pura inferior empieza a más tardar en la unidad $n_0-4$.

Si abunda $B$, las dos colas miden sus cortes desde $m\gamma$ en unidades $\beta$.
Entre dos índices $j,j+1$ hay un corte inferior, porque sus grupos tienen tamaño hasta dos.
Eso cubre la ventana nueva.
Si abunda $C$, el corte superior tiene forma $(k-1)\beta+j\gamma$.
Entre los índices $j-1,j$ del final inferior hay un corte.
Su desplazamiento vale $\beta-\gamma$ o $\beta$, ambos admisibles.
El único posible extremo impropio inferior excede toda ventana superior propia.
Así, los testigos finitos alcanzan para todas las poblaciones.

## Verificación del resto

Revisamos $1\le k\le13$, $0\le m\le13$, $\min(k-1,m)\le2$.
Enumeramos todas las multiplicidades de los cinco grupos $BB,BC,CC,B,C$ en ambas filas.
Para cada par construimos la cola superior descrita.
Buscamos una permutación inferior mediante programación dinámica sobre sus cantidades pendientes.

En un corte inferior $c$ ya comprobamos todos los comienzos superiores $u\le c$.
Sea $u_0$ el primer comienzo estrictamente mayor.
Podemos añadir una parte de peso $w$ exactamente cuando $c+w\le u_0+\beta$.
En efecto, así cubrimos todas las nuevas ventanas con comienzo entre $c$ y $c+w$.
Si ningún comienzo sigue pendiente, puede añadirse cualquier parte.
La condición de cuatro unidades finales se impone al colocar cada grupo que contiene el color escaso.
Después de colocarlo deben quedar al menos cuatro unidades del color abundante.
No exigimos esta condición cuando ambas poblaciones son menores que doce.

Cada decisión depende de signos de diferencias $i\beta+j\gamma$.
Los coeficientes absolutos relevantes no superan catorce.
Se comprobaron todas las razones reducidas $\beta/\gamma\ge1$ con numerador y denominador hasta catorce.
También se probaron sus cámaras intermedias y el intervalo superior.
Por constancia de los signos, el control vale para todos los pesos positivos.
El registro cuenta 1.604.992 pares de particiones comprobados, con 598.528 guardas finales.

Esto demuestra el lema de la frontera.
Para un solo $p$, insertamos su contracción antes de la pila de dos colores.
Su masa determina la cantidad de pisos iniciales y queda libre.

Para varios excepcionales, los eliminamos primero.
Podemos empezar por el único peso sin cota.
En cada fila, situamos primero los grupos no excepcionales.
Después van los excepcionales supervivientes, individuales, en orden inverso de eliminación.
La última fila excepcional usa el orden libre del lema.
Los cortes entre los excepcionales superiores ya estaban en la fila inferior.
Antes de ellos, toda brecha mide a lo sumo $2\beta$.
Así basta que la masa excepcional siguiente alcance $2\beta$.
La inclusión por ventanas y la identidad de eliminación y contracción completan ambas afirmaciones. ∎

**Variante.** Pueden existir triples formadas íntegramente por excepcionales de un mismo peso $\alpha\ge2\beta$,
si tampoco hay triples con exactamente dos excepcionales.
Su sección interior consta ahora de partes $\alpha,2\alpha$.
Como ambos cortes son múltiplos de $\alpha$ desde el mismo origen, cada ventana alcanza un corte.

[Verificador exhaustivo](frontera_dos_colores.cpp) · [Registro](frontera_dos_colores.log).

[Reconstrucción de 180 espacios ponderados](incidencias_frontera.py) · [Registro](incidencias_frontera.log).

[Ejemplo sobre coordenadas racionales](ejemplo_racional_dos_colores.py) · [Coordenadas, diez triples y conteo](ejemplo_racional_dos_colores.log).
Sus trece clases realizan los siete tipos de triple compatibles con un solo excepcional.

[Revisión independiente por sufijos](../local/rev_frontera_libre.cpp) · [Registro](../local/rev_frontera_libre.log).
[Segunda revisión por ventanas saltadas](../geometry/rev_frontera_libre.cpp) · [Registro](../geometry/rev_frontera_libre.log).

La [inserción de parejas distintas](UNIR_DOS_COLORES.md) baja el umbral de $2\beta$ a $\beta+\gamma$.
