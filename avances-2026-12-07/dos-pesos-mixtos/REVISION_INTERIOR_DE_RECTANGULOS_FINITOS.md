# Revisión de Interior de las frecuencias de cada rectángulo

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones al alcance de
[Interior de las frecuencias de cada rectángulo](INTERIOR_DE_RECTANGULOS_FINITOS.md).
La segunda lectura incluye la simplificación del §4 propuesta
en la revisión. La instancia revisora es autora de la nota previa
Cara cuadrada, que a su vez tiene revisión independiente.

## 1. Marcos y separación

Si una celda puede mejorar su edad al juntar copias, se
encuentra a distancia a lo sumo $D$ de la unión. Su vecindad
relevante está dentro de los dos marcos en ese cruce, o de
los cuatro en un cruce doble. El patrón regular con fase común
ya tiene la marca más cercana en el propio cuadrado. Así se
conservan los histogramas al tomar un lado común. Cuando se
añade un marco por fuera, las edades solo pueden cambiar cerca
del borde y se mantiene la admisibilidad porque los triángulos
son interiores a sus respectivas piezas.

En la esfera del dual de $E_{a,D}$ se usa el hemisferio
$w(R)\ge0$. Los abiertos correspondientes a la positividad
en cada histograma lo cubren, una vez excluidos los funcionales
de soporte no nulos y usando la aproximación de $R/(ab)$.
La subcubierta finita excluye también cualquier separación
estricta de $R$. Esto da la interioridad relativa enunciada.

Para la reparación del §3, una marca en conflicto con la
inserción en $x+(a-1,a-1)$ tendría ambos desplazamientos desde
$x$ no negativos y la suma a lo sumo $3a-3$. Así el umbral
incluye la igualdad. Los bordes quedan protegidos porque las
celdas sin cubrir están en el entorno de la separación entre
las dos zonas. La frecuencia límite es la periódica al quedar
solo una banda de anchura acotada y los períodos parciales
de los extremos.

## 2. El intervalo entre ambos regímenes

En TDRL1, después de pasar a una subsucesión, el coeficiente de
$H$ respecto al área del cuadrado permanece estrictamente positivo.
El del relleno $R$ no afecta al funcional. El primer diagrama
necesario de la nota tiene como numerador
$1-z^{2a}-2z^b+2z^L$, igual al de $2R-[a]^2$ con el mismo
denominador $(1-z)^2$. Sus tres exponentes negativos son menores
que $L$, pues $b>a$. Se puede por tanto usar Cara cuadrada al
forzar $w([a]^2)=0$.

Restar de $F$ una función afín conserva los valores por la doble
raíz del numerador en uno. Los valores de $G$ que podrían
intervenir por encima de $2a$, además del extremo $L$, se
controlan con dos familias de histogramas. Para $2a<j<L$
se tiene $a<j-a<b\le2a$ y $L<2L-j<2b$. Los dos enteros vecinos
de $(2L-j)/2$ pertenecen a $[a,2a]$, estrictamente por debajo de
$L$. Los signos correspondientes fuerzan $G(j)=0$.
El argumento de este apartado también es válido para $b=2a$.

## 3. Controles propios

Antes de consultar el verificador de la nota preparé y ejecuté
un [control por sumas de coordenadas y uniones de triángulos](revision_interior_de_rectangulos_finitos/prueba.py).
Para 90 pares de lados se comprobaron con aritmética racional
los perfiles de los diagramas usados en la segunda versión,
junto con las tres familias de Cara cuadrada. No se presupone
en el programa la interioridad de esta última. También se
ensayaron 21 reparaciones con una retícula interior desplazada
por filas. Se cubrieron 743 625 celdas con 1 170 inserciones
adicionales en total. El ensayo usa un marco más corto que la
cota holgada de la prueba y comprueba directamente que se
conservan sus primeras $D$ capas.

El [registro](revision_interior_de_rectangulos_finitos/prueba.log)
se reproduce con Python 3.12, z3-solver y aserciones activas.

~~~sh
python3 -B revision_interior_de_rectangulos_finitos/prueba.py | diff - revision_interior_de_rectangulos_finitos/prueba.log
~~~

Tras el control propio leí el programa de la nota y también
reproduje su registro.
