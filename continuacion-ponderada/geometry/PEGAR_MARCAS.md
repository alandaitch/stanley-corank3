# Pegar paredes marcadas con distintos pesos y fusionar rayos contiguos

Una geometría apuntada tiene un centro $p$.
Sus rayos agrupan los puntos exteriores colineales con $p$.
Consideramos componentes apuntados con conjuntos exteriores disjuntos.
En cada componente ordenamos sus rayos y conservamos sus rectas exteriores.
Concatenamos las listas de rayos.
Podemos fusionar los dos rayos adyacentes en cualquier frontera entre componentes.
Completamos con rectas ordinarias todos los pares pendientes.
El resultado es un espacio lineal.
En efecto, cada par exterior del mismo componente conserva su única recta.
Cada par exterior cruzado comparte un rayo fusionado o determina una recta ordinaria.
Los pares que incluyen al centro pertenecen a su único rayo.

## Hipótesis locales

El peso exterior total del componente $i$ vale $W_i$.
Su escalera bidimensional $E_i$ usa los pesos de los rayos ordenados.
Un corte interno de peso acumulado $c$ aporta una caja $[0,W_i-c)\times[0,c)$.
Usamos sólo coordenadas enteras.
Una pared marcada contiene todas las esquinas de su escalera.
La distancia de un sitio mide los pasos mínimos hacia una marca dominante.
Cada paso aumenta una coordenada en uno.

Suponemos una pared marcada compatible con las rectas exteriores de cada componente.
Esto significa que su histograma cumple la identidad de [MARCAS.md](../raiz/MARCAS.md).
Además pedimos dos listas de los pesos individuales del componente.
La lista vertical recorre los rayos en su orden.
La horizontal recorre los rayos en orden inverso.
Dentro de cada rayo ambas listas pueden ordenar independientemente los puntos.
Cada marca tiene sus dos coordenadas en sendos extremos superiores de estas rejillas.
Aquí un extremo superior vale la suma parcial correspondiente menos uno.
Sin fusiones, basta que ambas listas contengan los pesos individuales en cualquier orden.
Permitimos componentes de un solo rayo, con escalera y marcas vacías.

**Teorema.** La geometría concatenada tiene una pared marcada compatible.
Admite cualquier peso positivo del centro, siempre que el espacio total tenga rango tres.

**Demostración.** Pongamos $Y_i=\sum_{k<i} W_k$ y $X_i=\sum_{k>i}W_k$.
Las franjas verticales son $I_i=[X_i,X_i+W_i)$.
Las horizontales son $J_i=[Y_i,Y_i+W_i)$.
Inicialmente conservamos todos los cortes entre componentes.

La celda diagonal $I_i\times J_i$ contiene exactamente $E_i+(X_i,Y_i)$.
En efecto, un corte interno exige el mismo rectángulo, trasladado a esa celda.
Los cortes externos del componente no entran en su celda diagonal.
En una celda $I_j\times J_i$ con $i<j$ cada sitio pertenece a la escalera.
Sirve cualquier corte entre ambos componentes.
Una celda con $i>j$ queda vacía.
El intervalo admisible de cortes para $(x,y)$ es $[y+1,W-x-1]$, con $W=\sum W_i$.
Esto verifica también todas las afirmaciones anteriores en los bordes enteros.

En cada celda diagonal trasladamos sus marcas originales.
Para $i<j$, subdividimos $I_j$ según la lista horizontal del componente $j$.
Subdividimos $J_i$ según la lista vertical del componente $i$.
Marcamos el rincón superior derecho de cada rectángulo elemental.

Consideremos ahora las fusiones permitidas.
Cuando varios rayos consecutivos se fusionan, retiramos sus cortes interiores.
Un sitio queda fuera exactamente cuando todos sus cortes admisibles desaparecen.
En la celda diagonal siempre bastaba un corte interno del componente, que permanece.
En la celda cruzada, las listas refinan los rayos.
El intervalo admisible contiene algún corte exactamente cuando sus dos rayos finales son distintos.
Para verlo, en orden global situemos el rayo de la coordenada vertical primero.
La coordenada horizontal recorre los rayos desde el final.
Los cortes entre esos rayos son admisibles, y ningún otro corte separa ambas coordenadas.
Por tanto desaparecen precisamente los rectángulos elementales entre puntos del mismo rayo fusionado.
Quitamos sus marcas.
Este argumento comprende fusiones acumuladas a través de componentes con un solo rayo.

Un sitio diagonal sólo tiene dominadores en la misma celda diagonal.
En efecto, aumentar $y$ sube el índice de fila.
Aumentar $x$ baja el índice de columna.
Un sitio ocupado exige que su índice de fila no supere el índice de columna.
Por consiguiente, cada distancia diagonal conserva su valor local.

Todo sitio cruzado restante llega al rincón marcado de su rectángulo elemental.
Cualquier marca dominante alcanza al menos su extremo horizontal.
Dentro de la misma franja esto sigue de la rejilla de puntos.
Al salir de la franja ya se superó ese extremo.
El mismo argumento alcanza el extremo vertical.
Así la distancia exacta es la suma de las dos distancias al rincón propio.
En particular las esquinas conservadas están marcadas.

Un rectángulo elemental de lados $a,b$ aporta $[a]_t[b]_t$ al histograma.
Es el histograma objetivo de la recta ordinaria con esos dos pesos.
En efecto, esa recta tiene dos clases y su dual da dos intervalos de longitudes $a,b$.
Las celdas diagonales aportan ya todos los histogramas de rectas exteriores internas.
Las celdas cruzadas supervivientes aportan exactamente los histogramas de todas las restantes.
La identidad de marcas proporciona el ideal puro para cualquier peso de $p$. $\square$

**Corolario.** Sean homogéneos los pesos exteriores de cada componente, con valores independientes $b_i$.
Basta conocer paredes marcadas para pesos exteriores unitarios.
En efecto, dilatemos cada pared por $b_i$.
Por cada marca $(x,y)$ retengamos $(b_i(x+1)-1,b_i(y+1)-1)$.
La distancia de cada punto dilatado vale $b_id$ más los dos residuos complementarios.
Esto transforma el histograma local en $[b_i]_t^2F_i(t^{b_i})$.
Es precisamente la dilatación de los histogramas objetivos de las rectas locales.
Las dos coordenadas de cada marca satisfacen automáticamente la condición de rejilla.
Así los pesos $b_i$ y el del centro pueden tomar valores distintos independientes.

Por ejemplo, cada componente puede tener hasta cinco puntos por recta exterior.
Sus rayos alcanzan cualquier tamaño permitido.
El [teorema para cinco puntos](../raiz/EXTERIORES_CINCO.md) admite cualquier orden local de rayos.
Entonces pueden elegirse libremente los rayos iniciales y finales de componentes con varios rayos.
Los interiores del componente también pueden tener rectas densas cubiertas por otros criterios locales.

**Control.** pegar_marcas.py reconstruye las rectas completas por pares.
Mezcla componentes afines sobre $\mathbb F_5$ y lápices con grupos internamente ponderados.
Incluye fusiones simples y fusiones múltiples a través de componentes de un rayo.
Calcula directamente todas las distancias y el histograma por incidencias.
