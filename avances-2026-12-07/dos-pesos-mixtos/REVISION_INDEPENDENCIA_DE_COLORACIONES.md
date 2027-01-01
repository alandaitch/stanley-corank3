# Revisión de la independencia de las coloraciones

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente por IA. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. Primera vuelta

Leí los §§1–4 de [Independencia de las coloraciones](INDEPENDENCIA_DE_COLORACIONES.md).
Resultado favorable a ICOLX1–4, con la hipótesis sin lazos de la nota.

**ICOLX1.** Al suprimir un punto, todos los términos del soporte que
conserven todos los colores se restringen a una familia compatible
después de identificar listas iguales. Cada coeficiente agrupado
es cero por inducción. Si el punto pertenece a una clase no unitaria,
el término escogido participa en ese argumento y por ello hay un cambio
en ese punto sin salir del soporte. El argumento no usa el signo
de ningún coeficiente. En el recorrido posterior, hasta la primera
repetición de color, el punto de salida de cada paso se puede elegir
entre los originales porque cada destino antes del retorno es nuevo.
Los distintos puntos así elegidos mantienen su color de llegada al comparar
los extremos del recorrido. Hay un ciclo simple entre esos cambios,
también en característica dos.

**ICOLX2.** Con el mayor elemento elegible en la involución, su condición
y la de todos los mayores permanecen intactas. Cuando una base contiene
un circuito roto, el elemento que completa el circuito está fuera de
ella. En la relación alternada solo se pueden cambiar elementos del
circuito por el que se agregó, estrictamente menor. La eliminación
lexicográfica reconstruye todas las coordenadas a partir de las NBC
sin divisiones. Para la proyección a $S$, el orden que pone $S$ primero
asegura que un circuito roto dentro de $S$ no puede proceder de un
circuito que contenga algún elemento exterior. La única posibilidad
aparente sería un lazo exterior, excluido por hipótesis.
La imagen de la proyección tiene dimensión $b(S)$, incluso cuando
algunas filas caen a cero o se identifican.

**ICOLX3.** Si hubiera un contraejemplo mínimo, cada transversal de
la lista solicitada es base, y la lista es sobreyectiva. Cada ciclo
simple en su comparación con otra lista usa a lo sumo un punto de
cada color inicial. Se puede quitar un punto de una clase repetida
sin perder el ciclo ni la sobreyectividad de la lista solicitada.
Por minimalidad hay una lista disponible que coincide en los demás
puntos. Su comparación con la otra da el mismo ciclo, prohibido.
Esto justifica la admisibilidad de la lista adicional en $S$,
contradiciendo la saturación heredada de ICOLX2.

**ICOLX4.** La potencia de grado total en el numerador de las cajas
cuenta únicamente los sitios distintos, con signo $(-1)^r$, pues
el mínimo por coordenadas de dos sitios distintos de igual suma
tiene suma estrictamente menor. En la prueba de compatibilidad la
diferencia de volúmenes cuenta la multiplicidad excedente por grupos,
es acotada y afín para todo $x\ge0$. El conjunto de cruces que carecen
de cobertura en cero debe ser nulo, por monotonía puntual.
Un ciclo da una contradicción de volumen positivo, no limitada a un
borde. En efecto, ambos sitios tienen cada coordenada del ciclo al
menos uno cuando se da peso uno a los puntos escogidos. La suma de
lados de la intersección supera la masa exterior. Sus lados restantes
son positivos, así que un pequeño producto de intervalos interiores
cerca de la esquina superior todavía supera esa masa en la suma de
las coordenadas. Finalmente, un determinante entero no nulo sobre
todo cuerpo no puede tener un divisor primo.

## 2. Segunda vuelta

Repasé las pruebas de la versión que incorpora los controles del §5.
La aclaración al comienzo del paso inductivo de ICOLX1 es correcta.
En rango uno la única coloración es constante y su vector tiene
todas las entradas iguales a uno. Los casos restringidos de rango
insuficiente son nulos por el convenio explícito de ICOLX2.
No encontré objeciones pendientes.
Los resultados prueban condiciones necesarias en todos los rangos
y la afirmación de recuperación bajo saturación. La suficiencia en
rango tres se cita por [FTUPX2](FIBRAS_DE_TIPOS.md).

## 3. Control independiente

Preparé el [programa](revision_independencia_de_coloraciones/revision.py)
sin consultar el programa ni el registro de la nota.
Para $1\le r\le m\le5$ enumera los sistemas no vacíos de bases de
rango $r$ que cubren los $m$ elementos y cumplen intercambio.
Determina las bases NBC por el mínimo de cada circuito fundamental
y compara su cardinal con la suma alternada de partes generadoras.
Enumera las familias admisibles maximales mediante las ordenaciones
topológicas posibles para cada pareja y el algoritmo de Bron y Kerbosch.

En cada familia maximal se comprueba que los menores sobre las
coordenadas NBC dan filas independientes sobre todo cuerpo.
Se reducen las filas por operaciones de columna enteras invertibles,
exigiendo en cada etapa un pivote de valor absoluto uno.
Como las demás entradas de esa fila se anulan, se puede limpiar su
columna por operaciones enteras de fila. La independencia se hereda
por subfamilias. Se verifican también la no negatividad del defecto
en cada restricción y su monotonía al añadir un elemento.
Para pasar de una familia maximal a una subfamilia alcanza observar que
la pérdida de filas distintas después de restringir no aumenta al
retirar filas de la familia.

El [registro](revision_independencia_de_coloraciones/revision.log)
cubre 221 matroides etiquetados y 21 777 familias maximales.
De ellas, 2520 tenían defecto positivo en el conjunto entero.
Después de concluir el control leí los ensayos del autor.
Complementan estos cálculos con listas de siete puntos, recuperación
por transversales y determinantes en rangos hasta ocho.

~~~sh
cd revision_independencia_de_coloraciones
python3 -B revision.py | diff - revision.log
~~~
