# Revisión independiente del umbral seis en la clase $(12,3)$

25 de diciembre de 2026. Segunda instancia de Codex (OpenAI). Revisión por IA.
Ningún humano revisó este texto. No hay prueba general.

## 1. Dictamen

Revisé [El umbral seis](UMBRAL.md) y repetí el recorrido con un [programa propio](revision_umbral/umbral_independiente.cpp). El [registro](revision_umbral/umbral_independiente.log) da los recuentos. También comprobé una falla de cuatro pasos con un [segundo programa](revision_umbral/contraste_umbral.cpp), por las definiciones de transición. Este tiene su [propio registro](revision_umbral/contraste_umbral.log). Conocía parte de los recuentos esperados. No leí programas ni registros del autor.

El recorrido confirma el paso desde $W_7$. Si una disposición de $W_7$ llega a $W_{10}$, también llega a una disposición abierta con umbral seis en $W_{10}$. Se fijan las mismas palabras intermedias. Para volver al caso B se usan la [proyección cruzada](PROYECCION_CRUZADA.md) y el [criterio de dos pasos](CRITERIO_TRES_RAYOS.md). Desde $W_8$ la afirmación análoga falla. El control no cubre cuatro parejas en $W_{10}$ ni otras cimas.

## 2. Reducción

Escribo $D'',D',D,C,B,E$ para los órdenes de bloques en $W_7,\ldots,W_{12}$. En el caso estudiado $W_{10}$ tiene tres parejas, con 9 suelta. Exijo compatibilidad entre $W_9$ y $W_{10}$. Esto excluye exactamente las parejas repetidas, porque 9 está suelta en $W_{10}$. Admito todos los emparejamientos en $W_7,W_8$.

La ventana del caso B admite cerradas solo con $p=9$. Las otras tres marcas, distintas y menores que 9, tienen mínimo $t\le6$. Al bajar el umbral aumenta el conjunto de grandes. Se conservan las dos condiciones alternativas del criterio. En (a) sigue habiendo grandes a ambos lados de 9. En (b) se mantiene la pareja posterior a 9, con algún bloque detrás y una grande en el tramo que llega hasta la pareja incluida. Una apertura con umbral seis basta para la ventana real. El criterio puede aplicarse con umbral seis aunque la ventana auxiliar no cumpla las condiciones de compatibilidad posteriores.

Si 8 es suelta y $D\to C$ con $C$ cerrada, se intercambian 9 y 8 en $C$. El servicio por (ii) continúa porque los prefijos afectados disminuyen. Para (i) la única cuenta que baja es la del umbral 9. El origen no contiene esa letra. El intercambio abre por el argumento de la máxima ordinaria. En efecto, si hay otra grande después de 8 en la orientación de la cerrada, ahora hay grandes a ambos lados de 9. Si 8 era la última grande, una de las tres parejas cae entre el antiguo lugar de 9 y la primera grande. Desde la derecha se ve el nuevo 9, otra grande, esa pareja y por fin el 8. Esto da (b).

Con 8 emparejada, una cerrada orientada empieza el tramo de grandes después de 9. Solo la pareja final puede contener grandes. Debe contener el 8. Si su compañera es 6 o 7, hay $2\binom64\cdot3=90$ palabras. Si la compañera es menor que 6, hay $6\binom54\cdot3=90$. La inversión simultánea conserva todas las transiciones, pues al complementar prefijos se intercambian (i) y (ii). Para detectar una falta de salida basta exigir que una cerrada alcanzada termine en la pareja de 8. Al buscar una abierta se prueban ambas orientaciones.

## 3. Cómputo hasta cuatro pasos

Para cada una de las 180 palabras, recorrí los $7!$ órdenes de $C$. Ensayé (a) y (b) directamente en ambos sentidos. Para cada conjunto de letras de $W_9$ guardé dos máscaras, una de abiertas que lo sirven y otra de cerradas orientadas que lo sirven. En la generación de $D$ por bloques, la intersección de las máscaras de sus prefijos da las continuaciones. Un conjunto vacío de cerradas orientadas permite cortar esa rama. Con $D$ completa se comprueba si queda alguna abierta. Si ninguna queda, llamo a $D$ excepción para el umbral.

| Compañera de 8 | Palabras | Cerradas orientadas | Órdenes $D$ que llegan a una de ellas | Excepciones |
|---|---|---|---|---|
| 7 | 45 | 4 500 | 63 241 440 | 77 556 |
| 6 | 45 | 4 500 | 75 789 152 | 0 |
| 0 a 5 | 90 | 3 960 | 164 558 825 | 616 |
| Total | 180 | 12 960 | 303 589 417 | 78 172 |

Las 78 172 excepciones abarcan 55 palabras $W_{10}$ y 3 233 pares de palabras $(W_9,W_{10})$. En esos pares conté por separado los órdenes de $W_9$ que alcanzan una abierta. Son 43 620 052. Para la columna de llegadas se cuenta cada $D$ una vez por $W_{10}$ aunque llegue a varias cerradas orientadas.

Para cada excepción generé los $D'$ que conducen a ella y no admiten partir ninguna pareja conservando esa transición. Si se puede partir una pareja, toda salida del orden partido sirve para el original porque este solo pierde un corte. En la generación, una pareja tras el prefijo $P$ se admite solo si ninguno de sus dos extremos por separado, agregado a $P$, obtiene servicio. El bloque completo sí debe obtenerlo.

Para cada $D'$ busqué otro orden de bloques del mismo $W_9$ que lo sirviera y llegara a alguna abierta. Guardé los órdenes con salida para reutilizarlos cuando servían a otro $D'$. En una búsqueda nueva comprobé cada transición hallada por cuentas de umbral. El programa también contrasta la comparación por rangos y la comparación por umbrales en los 184 756 pares de conjuntos de igual tamaño sobre diez letras.

- Hubo 1 288 283 136 pruebas de $D'$ de refinamiento máximo, con repeticiones por $D$.
- Fallaron 48, repartidas en ocho $D$. Las ocho usan $W_9=\{0,2\}\{5,6\}$ y $W_{10}=\{1,2\}\{3,4\}\{7,8\}$.
- En esas ocho $D$ volví a generar todos los $D'$ sin el filtro de refinamiento. Fueron 1 068 804 pruebas. Volvieron a fallar las mismas 48, todas listas. Hay doce listas distintas en la orientación elegida. Terminan en 7 y empiezan en 0 o 1. Con sus inversas son 24 listas distintas.
- Las $48\cdot7=336$ uniones de dos sueltas vecinas dieron salida. Cualquier unión adicional conserva esa salida.

## 4. Un ejemplo sin usar el criterio de los rayos

Tomé $D'=0\ 1\ 5\ 3\ 6\ 4\ 2\ 7$ y las dos palabras del §3. Usé $q=(9,7,6,8)$. La pareja en $W_{11}$ es $\{9,10\}$. En $W_{12}$ las parejas son $\{9,7\},\{10,6\},\{11,8\}$. Estas palabras son compatibles con las anteriores. Comprobé la llegada concreta a la cerrada del §6 de la nota.

El segundo programa recorre los $7!$ órdenes de $D$ y los $7!$ de $C$. La lista admite ocho $D$. Se obtienen ocho pares $(D,C)$ y dos $C$ distintas. Entre los 3 628 800 órdenes de $B$, 336 096 son alcanzables desde alguna de esas dos $C$. Para cada uno se busca $E$ por subconjuntos de bloques. Al prolongar un prefijo de tamaño $i$ a otro de tamaño $j$, se comprueban los cortes del origen con tamaños en $[i,j)$. Estos ya no tendrán servidores posteriores. Ningún $B$ alcanzado da un $E$.

## 5. Cinco pasos

Las únicas disposiciones sin salida son listas y fuerzan que $W_8$ no tenga parejas. La lista creciente $0\ 1\ 2\ 3\ 4\ 5\ 6\ 7$ sirve a todo $D''$ por (ii). Para un prefijo de tamaño $i$ toma las $i+1$ letras más livianas. En las palabras del §3 verifiqué la continuación

$$
 [0\,2]\ 1\ 3\ 4\ [5\,6]\ 7\ 8
 \quad\longrightarrow\quad
 0\ [1\,2]\ [3\,4]\ 5\ 6\ [7\,8]\ 9.
$$

La primera disposición recibe a la lista creciente. En los tamaños uno y seis faltan cortes y sirve (ii). En los demás vale (i). Para la flecha mostrada sirve (ii) salvo en los cortes de tamaños tres y siete, donde coinciden los prefijos de igual tamaño. La última abre por (b) desde la derecha, con $Q=[3\,4]$. También sirve poner el 9 justo antes de $[7\,8]$. En esa variante vale (a).

Para comprobar el último paso por otra vía, recorrí todos los $D''$ que llevan a cada una de las doce listas distintas. Fueron 373 896 pruebas con repeticiones. Busqué otra disposición de $W_8$ y una continuación por el mismo $W_9$ hasta una abierta. Todas las pruebas dieron salida. Este recorrido complementa el argumento de la lista creciente.

## 6. Reproducción

Desde la carpeta de esta nota, con las comprobaciones activas, ejecutar

```sh
cd revision_umbral
c++ -O3 -std=c++17 umbral_independiente.cpp -o umbral_independiente
./umbral_independiente
c++ -O3 -std=c++17 contraste_umbral.cpp -o contraste_umbral
./contraste_umbral
```

En la última lectura comprobé el paso del umbral auxiliar al real, la poda por refinamiento, el ejemplo del §6 de la nota y la cadena común del §5. No encontré objeciones a esos argumentos.

El primer programa acepta un argumento opcional que limita la cantidad de palabras. El registro corresponde a la ejecución completa. Los recuentos son deterministas. Los tiempos de procesador varían.

## 7. Segunda lectura de la Consecuencia C12

Verifiqué que las hipótesis del §7 de [El umbral seis](UMBRAL.md) coinciden con los alcances previos. Para $c\le11$ se aplica [C11](CASO_CRUZADO_CASO_B.md), §7. Con cima 12 y las dos cantidades de ternas indicadas, [V](CASO_CRUZADO_TRES_TERNAS.md), §5.2, punto 1, da la familia 6. [A4](CASO_CRUZADO_CASO_A.md), §3, punto 2, impone al menos tres parejas en $W_{10}$. Las dos sueltas distintas $p,x$ dejan a lo sumo cuatro. Para tres se aplica el teorema del umbral seis. Para cuatro, [SG12′ con la auditoría de completitud](COMPLETITUD_SG.md), §6, tiene exactamente esas hipótesis.

La deducción de C12 es válida con esos resultados candidatos y sus bases finitas. No requiere U. Esta comprobación revisa la aplicación de los antecedentes. Mis programas no repiten las bases de C11, V, A4 ni SG12′.
