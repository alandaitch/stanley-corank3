# Revisión de Un peso exterior distinto

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[Un peso exterior distinto](UN_PESO_EXTERIOR_DISTINTO.md), UPED1.

## 1. Ajustes en el sufijo

Al poner primero el peso $a$ en su grupo, todos los posteriores
tienen peso $b$. La columna de ese peso excepcional queda fija
y el resto de los incrementos se puede permutar conservando los
productos. En las columnas de ancho $b$ la suma de alturas módulo
$c$ y la clase común módulo $g$ son exactamente las condiciones
de IAL, §3 para ajustar los residuos. Si $h<m$, tras fijar los
primeros $h$ a la altura de la columna cero módulo $c$ se puede
corregir la suma en la última columna, porque solo se requieren
cambios múltiplos de $g$. Si $h=m$ no quedan parejas libres
para otra lista y se parte de una altura común.

En el primer tramo las cimas descienden de $b$ en $b$ y se
mantiene constante la suma de coordenadas de las esquinas.
En el siguiente tramo cada descenso es menor que $c$, gracias
al orden de incrementos y a la elección de las bases.
Es válido también para $c=b$. Un rectángulo de altura cero
se omite y la siguiente esquina solo puede quedar más alta.
Las marcas de IAL se mantienen a distancia horizontal al menos
$b$ de la frontera con la columna cero. En ésta la altura propia
de una capa ordinaria basta para la comparación, aun con $a$
arbitrario. Las celdas de una lista tienen su destino a altura
menor que las marcas de la operación siguiente y abscisa menor
o igual en cualquier columna posterior.

## 2. Cuenta y control

Cada exterior de la derecha se cuenta exactamente una vez entre
los compañeros de grupo de la columna cero. Las restantes parejas
dan en total $\binom m2$ incrementos para las columnas del sufijo.
Así coinciden los residuos de la primera columna y la suma de los
del sufijo con los datos finales. Al completar las alturas se usan
$R$ productos $[a][c]$ y en la parte de ancho común $mR$ productos
$[b][c]$, pues ambas operaciones de IAL preservan la cuenta por
área dentro de esa parte. La elección de $R$ cubre todos los
costos por encima de las bases de las listas.

Antes de consultar el código de la nota adapté mi control de
IAL1 para el nuevo [programa](revision_un_peso_exterior_distinto/prueba.py).
Ensayé 120 tableros con 214 listas de $0<h<m$ y 44 casos de
$h=m$. Se hicieron 965 cambios de etiquetas y 404 de alturas.
Los numeradores por grupos coincidieron con las cuentas obtenidas
por vecindad en 2 961 663 celdas, incluyendo $a=1$ y $a=4b+3$.

El [registro](revision_un_peso_exterior_distinto/prueba.log)
se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_un_peso_exterior_distinto/prueba.py | diff - revision_un_peso_exterior_distinto/prueba.log
~~~

En la segunda vuelta consulté el código de la nota y reproduje
su registro sin diferencias.
