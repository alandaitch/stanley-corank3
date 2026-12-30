# Revisión de Alturas por paridad

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Dos lecturas independientes de [Alturas por paridad](ALTURAS_POR_PARIDAD.md)
sin objeciones. Revisión por otra instancia de Codex. Ningún humano
revisó el texto.

## 1. Comprobaciones de la prueba

La no anulación usada en el §1 es la del
[conteo de Tutte](IMPARES_EN_CUALQUIER_RANGO.md), §2. No requiere
partición previa. Tras contraer un punto de una matroide simple se
pueden retirar las clases pares y reducir las impares a un representante
en la suma de signos. Si baja el rango la contribución es cero y la
eliminación del punto no colazo ya daba un término positivo. Esto
incluye la base de rango cero.

El argumento de Vandermonde separa todas las clases en una sola
dirección. La saturación se usa para el retículo de **todas** las
soluciones enteras de las ecuaciones homogéneas sobre el subespacio.
Así su reducción tiene dimensión correcta aunque una base inicial
elegida con denominadores comunes pudiera perder rango módulo dos.
Cada soporte obtenido es no generador y, si tiene tamaño máximo,
debe ser cerrado de rango $q-1$. Al derivar solo contribuyen conjuntos
que generan el hiperplano más un punto exterior. Los términos
interiores se anulan al conservar el factor exterior de valor cero.
El signo queda dado por $(-2)^{q-1}$ y el factor de Tutte no nulo.

La comparación de las dos derivadas obliga a que las coordenadas
intercambiadas sean iguales sobre el espacio racional, en contradicción
con las paridades del primer levantamiento. El último paso a
$V+\mathbb Q^F$ mantiene todas las coincidencias anteriores, porque
los indicadores de una clase ya coinciden sobre $F$. Así la cota para
la dimensión da la igualdad de espacios.

En el §2 se puede pasar primero al grupo de exponentes de ambos
miembros ampliado por $Z$, y después dividirlo por $Z$. Cada factor
del eje elegido se anula y solo importan las clases de las sumas de
pesos. Cuando hay $m-K$ alturas y los pesos son independientes, la
cota de dimensión implica que esas alturas son independientes y
pertenecen al espacio de los pesos. La igualdad identifica el espacio
exterior preciso.

En el §3 el límite de $U$ para una longitud de camino sigue siendo
válido tras incluir exponentes aislados, que no necesitan aristas.
El menor de orden $k$ de $R$ se elige con filas y columnas independientes.
La relación por cofactores con una fila adicional, calculada sobre las
columnas elegidas, vale en todas las columnas porque las elegidas
generan el espacio de columnas. Al transferir la relación a $B$ el
límite requerido es $(k+1)!U^k$, dentro de la hipótesis incluso cuando
$k=m-1$. Con la igualdad de rangos, la misma combinación de las filas
independientes determina cada otra fila en ambas matrices.

## 2. Refuerzo sobre denominadores

En el caso de igualdad del §3 se pueden expresar los pesos exteriores
como combinaciones de alturas con denominadores **impares**. Para
pesos racionalmente independientes y el mínimo de alturas, en el
§2, se tiene la misma afirmación.

Para la afirmación finita, trabaje con los símbolos de alturas como
base de $\mathbb Q^{m-K}$. Dé a cada peso exterior su vector $v_p$
en esa base mediante las filas de (6) que se eligieron. Se trata de
vectores formales. Los pesos en $F$ se dejan aparte como variables
independientes. Por la observación sobre todas las filas, dos
subconjuntos de la misma componente tienen la misma intersección
con $F$ y las sumas de sus vectores exteriores difieren en un
elemento de $\mathbb Z^{m-K}$. Por tanto los $\mu_D$ siguen sumando
cero al agrupar por ese par de datos, tomando las sumas exteriores
módulo $\mathbb Z^{m-K}$. En el caso de pesos independientes se
obtiene lo mismo directamente de (4) al tomar clases módulo el
retículo generado por las alturas.

Sea $G$ el grupo finito generado por las clases exteriores en
$\mathbb Q^{m-K}/\mathbb Z^{m-K}$. Si tuviera orden par, existiría
una forma no nula $G\to\mathbb F_2$. En efecto, la duplicación
tendría núcleo no trivial y $G/2G$ sería un espacio binario no
trivial. Dé a cada punto de $F$ el signo menos y a los demás puntos
los signos de esa forma sobre sus clases. En cada grupo de términos
del párrafo anterior el monomio evaluado tiene un signo constante,
por lo que $P_N$ se anula. Pero los signos menos contienen todo el
hiperplano y al menos un punto exterior, así que generan. Esto
contradice el conteo de Tutte. El orden de $G$ es impar, y ese orden
sirve como denominador común.

## 3. Verificaciones auxiliares

El [programa independiente](revision_alturas_por_paridad/prueba.py)
se escribió antes de leer el del autor. El
[registro](revision_alturas_por_paridad/prueba.log) se reproduce en su
carpeta mediante

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Enumeré las matroides simples etiquetadas de uno a cinco puntos por
intercambio de bases. Para cada una se calcularon las sumas en
signos y las derivadas coordenadas. Se buscaron todos los subespacios
anuladores racionales de dimensión al menos $K$ del modo siguiente.
Se comienza sin ecuaciones y se agrupan los indicadores por igualdad
de formas tras imponer las ecuaciones disponibles. Si queda una
clase con suma positiva, debe unirse a alguna clase negativa, pues
solo puede haber fusiones al añadir ecuaciones. Se ensayan todas
esas uniones, reduciendo por eliminación exacta y cortando las ramas
que bajan de dimensión $K$. En los 60 ejemplos las 127 anulaciones
resultantes son exactamente las esperadas.

Para $U_{q,q+1}$ con $2\le q\le7$ tomé los pesos
$a_0,\ldots,a_q$ como potencias sucesivas de $C+2$ del §3, y $q$
sitios. El sitio $j$ parte de $(a_1,\ldots,a_q)$ y suma $a_0$
en la coordenada $j$. Verifiqué (4), los grafos, las cancelaciones
y los rangos de $B,R$ y su concatenación en los 27 ejes.
Después leí el programa del autor y reproduje su registro sin
diferencias. Los controles no intervienen en la prueba.
