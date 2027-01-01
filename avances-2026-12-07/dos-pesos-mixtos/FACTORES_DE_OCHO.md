# Dos listas para cinco, seis o siete emparejamientos perfectos sobre ocho puntos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas asistidas por cómputo.
Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

En una simplificación de rango tres use un uniforme $Q$ de ocho puntos
y un conjunto $T$ de $k$ centros, con $5\le k\le7$ y $Q,T$ disjuntos.
Estos son todos los puntos. Cada centro da un emparejamiento perfecto
en $Q$. Las rectas largas que tocan ambas partes son precisamente las
ternas de un centro con una pareja de su emparejamiento.
Por tanto los emparejamientos de centros distintos no comparten parejas.
La geometría de $T$ puede ser arbitraria.

Use pesos enteros positivos como multiplicidades.
Ordene los puntos de $Q$ con pesos $b_0\ge b_1\ge\cdots\ge b_7$,
resolviendo los empates de manera fija.
Escriba
$$
         D=b_0-b_7,\qquad D_0=b_1-b_7,\qquad D_7=b_0-b_6 .
$$

**Teorema candidato FODX1.**
El vector $h$ de independencia del dual de la expansión es una O-sucesión pura
si al menos $k-1$ centros pesan al menos $D$.
Para cada centro elegido, entre cualesquiera tres de los restantes
siempre hay al menos uno que se puede liberar junto con el primero.
Se pide entonces la cota solo a los demás.
El segundo depende de los emparejamientos y del orden de $Q$.

**Teorema candidato FODX2.**
Si se impone una cota a todos los centros, basta el siguiente umbral.

* Para cinco y seis centros basta $\min(D_0,D_7)$.
* Para siete basta $\max(D_0,D_7)$.
  Salvo cuatro familias rotuladas del §3 basta también el mínimo.

**Aplicación.**
En un sistema de Steiner de quince puntos que contiene un plano de Fano,
tome ese plano como $T$. Las parejas de puntos del plano ya están cubiertas.
Para cada uno de los siete centros las ocho parejas de ese centro
con un punto exterior se distribuyen en cuatro ternas.
Sus emparejamientos agotan las 28 parejas exteriores.
Así $Q$ es uniforme y se aplican ambos resultados.
En particular basta que el mayor peso global sea a lo sumo el doble del menor.
La [prueba de los dos cuartetos](DOS_CUARTETOS_BINARIOS.md), DCBX1,
ya da esta última conclusión a mano en la geometría binaria truncada.
Aquí se admiten todas las factorizaciones.

## 2. El criterio discreto

Para un emparejamiento llamemos fila a uno de los $4!$ órdenes de sus parejas.
Un corte de índice $r$, con $1\le r\le3$, usa los $2r$ puntos de las primeras $r$ parejas.
Haremos dos listas de filas. En ambas se usarán avances positivos en sentido débil.
Al final invertiremos el orden de las cuatro parejas dentro de cada fila de la segunda lista,
sin invertir el orden de sus filas.

La primera fila de la primera lista debe terminar con la pareja de cero.
La primera fila de la segunda debe terminar con la pareja de uno.
Ambas listas deben tener al menos una fila.
Para pasar de una fila a otra de la misma lista, tome para cada índice $r$
los conjuntos $A,B$ de los dos cortes, primero el anterior y después el nuevo.
Calcule
$$
          d_i=|B\cap\{0,\ldots,i\}|-|A\cap\{0,\ldots,i\}|,
              \qquad 0\le i\le6 .
$$
Pida $d_i\in\{0,1\}$ en las tres comparaciones.
El avance de masa de cada corte es
$$
                   \sum_{i=0}^6 d_i(b_i-b_{i+1}),                    \tag{1}
$$
pues ambos conjuntos tienen el mismo tamaño.
Queda entre cero y $D$.
En la variante que fija el lugar de cero entre las cuatro parejas
de una fila a la siguiente se tiene $d_0=0$ y basta $D_0$.
Si se fija el lugar de siete, $d_6=0$ y basta $D_7$.
Los centros terminales de las dos listas no hacen transiciones.
No tienen cota.

Para justificar que basta el criterio use
[Dos cuartetos binarios](DOS_CUARTETOS_BINARIOS.md), §2.
Los cortes extremos no cambian. Al invertir las parejas en la segunda lista
los cortes son complementarios y los avances se vuelven negativos o nulos.
El punto de índice uno queda en la primera pareja de su fila inicial.
El lema de [Cuatro centros](CUATRO_SIN_COMPONENTES.md), §2,
da la base con las dos proyecciones.
Se insertan las dos listas en ejes distintos mediante
[Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md), §2.
Para sustituir la geometría interna de $T$ se necesita una proyección
para el orden de sus pesos dado por las dos listas.
Con hasta siete puntos sirve [Giro con rectas largas](GIRO_LARGAS.md), §1,
tomando un máximo como último punto, como se detalla en DCBX1, §7.
No se repitió el cálculo de esa referencia.
Con $T$ colineal se usa el vacío y para Fano sirve directamente DCBX2.

## 3. Enumeración

Forme todos los emparejamientos emparejando al menor punto disponible
con cada uno de los otros y recurriendo sobre los puntos restantes.
Esto los numera del 0 al 104 en orden lexicográfico de listas de parejas
con ambos órdenes crecientes.
Elija subconjuntos por índices crecientes, descartando las parejas repetidas.
No se exige que el subconjunto se pueda completar con más emparejamientos.

Para cada inicio $t=0,1$ y cada subfamilia no vacía $S$ guarde
las filas finales posibles de una lista con exactamente esa subfamilia
que empieza con una fila cuya última pareja contiene a $t$.
Para una sola fila se aplica la condición de inicio.
Para más de una, elija su emparejamiento final $M$.
Desde las filas finales guardadas para $S\setminus\{M\}$ pase a las filas
de $M$ por las comparaciones del §2.
La recurrencia es exacta por retirada de la última fila.
La memoria se comparte entre distintas familias.

Para cada familia divida sus emparejamientos en dos subconjuntos no vacíos.
Use los datos de inicio cero en el primero y de inicio uno en el segundo.
Para el umbral $D$ anote las parejas no ordenadas de centros que pueden
ser terminales simultáneos.
La tabla clasifica por el número de parejas terminales ausentes.

| Centros | Familias | Cero ausentes | Una ausente | Dos ausentes |
|---|---:|---:|---:|---:|
| 5 | 137 592 | 137 531 | 61 | 0 |
| 6 | 43 680 | 43 452 | 224 | 4 |
| 7 | 6 240 | 6 004 | 220 | 16 |

Quedan a lo sumo dos ausencias, lo que prueba FODX1.
En las dos variantes de FODX2 solo se comprueba la existencia
de dos listas, sin prescribir sus terminales.
Para cinco y seis centros no hay fallos en ninguna variante.
Para siete centros fallan solo las siguientes familias en la variante indicada.

| Lugar fijo | Índices de los siete emparejamientos |
|---|---|
| 0 | 1, 15, 32, 53, 74, 82, 103 |
| 0 | 13, 22, 44, 55, 66, 75, 93 |
| 0 | 14, 17, 36, 59, 62, 81, 104 |
| 7 | 10, 29, 31, 50, 66, 85, 104 |

Las listas de fallos son disjuntas. Esto prueba FODX2.
Las ausencias se refieren solo al criterio de este texto.
No excluyen otros órdenes de pesos ni otras comparaciones de masas.


## 4. Reproducción

El [programa](factores_de_ocho.py) utiliza únicamente la biblioteca estándar
de Python 3.10 o posterior. Ejecútelo con las aserciones activas.
El [registro](factores_de_ocho.log) contiene los dos recuentos.
Las filas se codifican por 24 bits para cada emparejamiento.
En cada paso se intersectan las posibilidades de los tres cortes.
El control enumera todas las familias rotuladas de las tablas.
No incluye una búsqueda en los pesos, pues (1) da las ventanas en todo el orden fijado.
