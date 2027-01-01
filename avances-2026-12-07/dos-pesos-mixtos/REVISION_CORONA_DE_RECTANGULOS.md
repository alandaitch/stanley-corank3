# Revisión de Una corona teselada por rectángulos

1 de enero de 2027. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas. Ningún humano revisó este texto.

Revisé [Corona de rectángulos](CORONA_DE_RECTANGULOS.md) en dos vueltas.
Para cada uno de OCREX1 y OCREX2 terminé un control propio antes de consultar
el programa y el registro del autor. El resultado es favorable para ambos.

## Primera lectura

En OCREX1, al formar el bosque, cada nodo y cada hoja reciben un padre o una
posición de raíz. No hay componentes adicionales por la disminución estricta de
las masas. El carácter no entero de $d$ y la desigualdad $2d>d+1$ fuerzan
exactamente una hoja de cada tipo bajo una raíz de masa $d+1$.
Para las horizontales, si $j+A>i$, la divisibilidad por $r$ obligaría a
$i-b\ge p>q$. La igualdad de las dos integrales totales descarta después
toda desigualdad estricta en un tramo de longitud positiva.
Los coeficientes de cada coordenada quedan acotados por $q-1$,
lo que asegura su unicidad por $p>q$.

La contracción a los vértices virtuales solo necesita que cada misma coordenada
tenga una misma imagen. La igualdad de indicadores tras el colapso se obtiene
por sumas con signos y no requiere que el mapa sea monótono.
Las dimensiones de la baldosa de origen virtual suman $q$ porque hay tantas
baldosas enteras como esquinas maximales de la escalera virtual.

En §4 las dos holguras que suman $d$ se leen recorriendo baldosas
en una horizontal y una vertical justo dentro del noreste.
Su suma no entera obliga a que entre ambas aparezca precisamente un tramo de
longitud $d$ y ningún tramo entero. Esto da las dos abscisas virtuales posibles.
En §5 la altura alcanza $\beta d+q-1$ porque $\alpha+\beta=q-1$.
Cuando $k>s$ necesariamente $k>1$, y al repetir si $k-1>s$
la altura disponible también es estrictamente mayor que la base requerida.
En el segundo paso la escalera lateral de tamaño uno es vacía.
Las comparaciones de etiqueta fuerzan así tres abscisas virtuales distintas
si se viola la cota indicada.

En OCREX2 comprobé la partición por columnas y su reflejo, las dimensiones
restantes del centro y los contactos de etiquetas. La división del centro
impar no es simétrica, pero las dos primeras baldosas tienen la misma etiqueta
y por ello la comparación del contacto reflejado sigue siendo válida.
La continuidad en la igualdad de parámetros se puede aplicar a puntos
interiores a ambos lados de un contacto, como en la nota.

## Comprobaciones independientes

El [primer programa](revision_corona_de_rectangulos/revision.py) y su
[registro](revision_corona_de_rectangulos/revision.log) recorren 8073 estados
de teselaciones parciales para seis ternas de parámetros con $q=2,3,4$.
Las dimensiones candidatas salen de las piezas mixtas y de todas las divisiones
binarias enteras de la masa $q$ con orden de los hijos.
Se completaron 114 teselaciones, seis con vecina superior forzada y seis con
vecina derecha forzada. Se verificaron las expresiones de los lados,
la cobertura virtual y las restricciones de la raíz.
También se recorrieron 8673 ternas de parámetros con $2\le q\le18$,
$q<p\le43$ y $1<r<p$ coprimo con $p$. Se comprobaron 767 102 casos de
anchuras y 98 344 hipótesis de raíz larga.

El [segundo programa](revision_corona_de_rectangulos/reciproco.py) y su
[registro](revision_corona_de_rectangulos/reciproco.log) comprueban OCREX2
por igualdad de las sumas con signo de vértices, conteo del perfil y barridos
en ambos sentidos para los contactos. Se ensayaron 342 casos con $2\le q\le30$,
81 de ellos en la igualdad, con 113 067 rectángulos y 238 019 contactos.

## Segunda lectura

La versión final explicita la igualdad de etiquetas en el centro impar.
El programa del autor comprueba las incompatibilidades locales del §5
y verifica el recíproco con pruebas de áreas, contención, disjunción,
etiquetas y perfil. El registro concuerda con las cantidades del §7.
No quedaron objeciones.
