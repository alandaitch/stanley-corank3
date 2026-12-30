# Revisión de Lados impares en cualquier rango y ejes de altura mínima

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

En dos lecturas de los §§1–4 de [la nota](IMPARES_EN_CUALQUIER_RANGO.md)
no encontré brechas. La prueba es a mano. En particular verifiqué el
caso de igualdad en el rango binario, que requiere más que la cota
sobre el tamaño de los soportes.

## Conteo

Al restringir a $S$, una fila superviviente retiene exactamente su
contribución a los generadores contenidos en $S$. El signo al dividir
por $(-2)^q$ da uno si las $q$ intersecciones son impares y cero si
alguna es par. La inducción de positividad usa una eliminación simple
del mismo rango. En la contracción no hay lazos por simplicidad.
Si se borran las clases pares y se simplifican las demás, la
contribución de cada soporte generador queda multiplicada por
$(-2)$ una vez por clase del soporte, antes de dividir por
$(-2)^{q-1}$. Si no sobrevive el rango, la contribución se anula.
Esto cubre también la base vacía en la inducción.

## Núcleo y retículo

Todo vector del núcleo izquierdo tiene soporte no generador. Cualquier
conjunto de coordenadas que permita recuperar unívocamente el vector
y tenga cardinal igual a la dimensión del núcleo admite en particular
el patrón de todos unos. Si la dimensión es $K$, ese patrón no permite
otros unos. El soporte $D$ es maximal entre los conjuntos no
generadores, luego es un hiperplano.

Verifiqué el cambio a cero de una sola coordenada en ese patrón.
Cada punto retirado admite a lo sumo un reemplazo exterior. Los
puntos reemplazables están en toda base de $D$ y las columnas
exteriores en las nuevas coordenadas tienen soportes disjuntos
y pares. Un soporte no vacío sería un bloque de al menos dos puntos
en toda base de $D$. Además, el lado elegido que contenga uno de
ellos contiene el bloque y su punto exterior. Esto impide recibir
una base de $D$ ampliada por ese punto, pues cualquier lado elegido
que la corte toma al menos dos puntos de ella, incluso si pasa por
otro bloque. Para $q=1$ se tiene $D=\varnothing$ y la conclusión
es inmediata.

Al evitar $D$ se logra el mínimo por la cota inferior ya demostrada.
El menor impar tiene que usar precisamente el exterior de $D$.
Al incluir más columnas el índice entero divide al de ese menor.
La comparación con el rango racional opera en el sentido correcto
para trasladar la necesidad y la suficiencia.

## Alturas

En la fibra del §4 cada extremo inferior positivo coincide con la
altura de la caja que termina justo antes. La suma de longitudes
hasta una altura da el indicador correspondiente por unicidad, ya
que se puede completar la masa de ese subconjunto con su complemento.
Así se conserva el retículo al pasar de lados a alturas y viceversa.
La restricción a un subconjunto generador conserva las diferencias
de alturas para las filas supervivientes, que bastan para la cota.
Con el mínimo de alturas en el conjunto completo hay exactamente
tantos indicadores distintos como rango binario, de modo que el
determinante exterior es impar.

## Control independiente

Escribí y ejecuté [mi programa](revision_impares_en_cualquier_rango/prueba.py)
antes de consultar el de la nota. Parte de listas de bases verificando
intercambio. Incluye los uniformes simples con entre uno y seis puntos
y otros cuatro ejemplos. En cada geometría busca hasta 60 repartos
por cobertura exacta de generadores. Al procesar el mayor generador
aún libre en el orden entero de las máscaras, la fila que lo recibe
tiene necesariamente ese soporte, pues también recibe su propio
soporte. Se prueban particiones de ese soporte en lados no vacíos,
descartando intersecciones entre las familias que reciben.

El programa verifica la cobertura y el conteo impar en 34 406 pares
de reparto y subconjunto. Para los 595 repartos hallados trata las
366 278 620 210 selecciones agrupándolas incrementalmente por núcleo
izquierdo, sin enumerarlas una por una. Comprueba la cota, la
caracterización de igualdad y el logro del mínimo por cada hiperplano
de cardinal máximo. En los 28 058 pares de reparto y núcleo ensaya
también las bases de columnas de la representación del §3 por
inyectividad de la proyección. Los controles se limitan a ejemplos.

Reproduje el registro del autor y repetí mi [registro](revision_impares_en_cualquier_rango/prueba.log).
Desde la carpeta de la nota, con Python 3.10 o posterior y aserciones
activas, este último se reproduce con

~~~sh
python3 -B revision_impares_en_cualquier_rango/prueba.py | diff - revision_impares_en_cualquier_rango/prueba.log
~~~
