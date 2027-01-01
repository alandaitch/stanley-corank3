# Revisión independiente de Inserción por hiperplanos en una geometría binaria truncada

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [BHEX1, BHEX2, BHEX3 y OBFX](BANDERAS_DE_HIPERPLANOS.md).
No encontré objeciones pendientes.
Preparé el control propio sin consultar el programa ni el registro del autor.

## Primera vuelta

En la inserción de una clase lateral $A$ sobre el subespacio inferior
cada pareja usa una letra de ese subespacio y una anterior de $A$.
El elemento de la pareja queda determinado por la suma con el centro.
Por tanto hay exactamente un bloque por posición de la base.
Al separar las dos mitades, las parejas de la primera mitad solo usan la base menor.
Las posiciones intercaladas de $S_j$ quedan libres hasta alcanzar la segunda mitad.

Verifiqué la transición central de BHEX2.
Los $h_i$ de la última fila de $A_0$ permutan los $k_i$ dentro de las clases fijadas.
La condición 2 conserva las multiplicidades de pares de pesos dentro de cada clase.
La condición 1 permite usarlas en cualquier fila de $A_1$.
Para ello se suma $t+\ell+\lambda$ en $J$.
Así se puede elegir una biyección por cada par ordenado de pesos.
No hace falta que las mismas identidades se conserven durante todo el tramo.

En los cortes tras una posición intercalada el avance es $a(h_i)$.
Tras cada posición inferior vuelve a cero.
El corte final gana $a(0)$.
En los cortes intermedios vale la cota por la maximalidad de $\lambda$ en $A_0$.
Dentro de cada tramo los bloques fijos intercalados no alteran los avances.
Al pasar de un estrato al siguiente la apertura de los bloques conserva los cortes.
La última letra adicional proporciona la masa final.
El caso de lista vacía en dimensión cero también cumple la regla.

Para OBFX, en una clase ajena que tuviera cuatro puntos se podrían comparar
las dos sucesiones de traslaciones por $a,b$.
La igualdad de los dos resultados fuerza colores iguales porque dos es invertible.
En el segundo argumento, tres puntos de una clase ajena a una terna tricolor
quedan determinados en color por las tres ecuaciones de pares.
Las cuatro ternas resultantes exigen dos biyecciones decrecientes distintas entre los mismos dos pares.
Esto es imposible.
Si faltan las ternas tricolores, las dos ternas indicadas ya fuerzan colores iguales.
Las dos construcciones de igualdad dan las cotas enunciadas.

Sugerí precisar la posibilidad de cambiar etiquetas de una fila a otra
y la referencia a hojas individuales al alcanzar la cota de OBFX.
También sugerí el ejemplo de elección de bandera con dos pesos en dimensión cuatro.

## Segunda vuelta

Las precisiones se incorporaron y verifiqué también la variante BHEX3.
El último elemento de $R(C)$ es el peso del máximo de $C$ por el desempate fijo.
Intercalando en la última fila los pagos de $A_0$ con los de $A_1$
y agregando el centro final se recupera $R(A)$.
Así 2′ comprueba exactamente el multiconjunto requerido por la transición.
El argumento anterior por clases sigue valiendo cuando se usa la condición 2.

En la lista intercalada, elegir una mitad requiere el bit inferior de posición.
El primer bit de punto que se examina es en cambio el superior.
Si este último es irrelevante para el peso, las dos listas menores coinciden
porque los empates en copias iguales se resuelven del mismo modo.
La inversión de posiciones respeta así la disjunción de conjuntos de bits.
También comprobé la extensión a varios estratos en la versión final.
Cada mitad $A_0$ está en un estrato posterior y restringe sus bits de dependencia.
En dimensión cinco los dos bits del ejemplo varían sobre un mismo estrato de peso constante.
Esto separa las hipótesis de BHEX3 y BHEX2 para esa bandera.

Para el ejemplo bivaluado de dimensión cuatro, la repetición de una suma da cuatro puntos distintos.
La traslación por cualquiera de ellos produce el plano lineal de dirección.
Los cuatro puntos forman su clase lateral no nula en la envoltura tridimensional.
La elección de la recta del primer nivel permite entonces usar el criterio simple.
Es una construcción de pilas con los pares efectivos de la geometría.

Con centros de peso cero, al borrar sus letras no cambian los valores de los cortes.
Los bloques que desaparecen tenían masa nula.
Al omitir sus filas basta componer las ventanas, pues cada paso de pivote nulo es una igualdad.
Se recupera la pila de la restricción, bajo la hipótesis de rango tres.

## Control independiente

El [programa](revision_banderas_de_hiperplanos/revision.py) usa Python 3.10 o posterior
con `-B` y las aserciones activas.
Véase el [registro](revision_banderas_de_hiperplanos/revision.log).

Representé los vectores por enteros y usé suma binaria sin acarreo.
En cada fila recompuse las parejas de la geometría original.
Asigné las posiciones intercaladas agrupando por los dos pesos.
Reconstruí también las listas $R$ por navegación desde cada índice de posición.
Verifiqué los cortes completos, los maximales y el numerador de los divisores por columnas.

* Con bandera estándar y desempate por índice mayor probé las 128 asignaciones
  de pesos uno o dos en dimensión tres y las 32 768 en dimensión cuatro.
  Agregué cuarenta ejemplos de dos funciones variables en dimensiones cuatro a siete.
  Del total hubo 6 424 casos de constancia de una función en cada llamada.
  Otros 1 000 casos pasan BHEX2 sin esa constancia global en todas las llamadas.
  Los 25 512 restantes fallan alguna hipótesis de BHEX2 para la bandera fijada.
* En las 32 768 asignaciones de dimensión cuatro construí además la bandera bivaluada del §6.
  Todas pasaron el criterio de BHEX1 con esa nueva elección.
* Verifiqué otras 54 restricciones de pesos cero y veinte ejemplos que usan 2′ y fallan 2.
  Los últimos tienen dimensiones cinco, seis y siete.
* En total comparé 7 498 series y comprobé 775 741 ventanas, con 604 923 maximales.
  En dimensión tres recorrí todas las restricciones coloreadas para OBFX.
  Se obtuvieron las cotas seis y cinco.

Los ensayos de series corresponden a los casos admitidos por las hipótesis ensayadas.
No se usan para demostrar las familias infinitas.
