# Hasta catorce caídas con suficientes puntos

30 de diciembre de 2026. Pruebas candidatas con resultados
asistidos por cómputo. No hay prueba general.
Ningún humano revisó este texto.

## 1. Resultado

Quitamos los colazos de un matroide de corrango tres.
Llamamos $h$ al vector de independencia resultante.
La simplificación de su dual $N$ de rango tres tiene $m$ puntos,
con las multiplicidades como pesos. Para una recta $A$ se llaman
centros sus puntos y exteriores los demás. Su masa exterior es
la suma de los pesos de los exteriores.

**Teorema candidato CATOZ1.** Si $h$ tiene a lo sumo catorce
caídas estrictas y $m$ es suficientemente grande, entonces
$h$ es una O-sucesión pura. Se admiten pesos arbitrarios.
No damos un umbral explícito.

## 2. Qué listas bastan

Fijemos $k\ge2$. Si hay contraejemplos con a lo sumo $k$ caídas
y $m$ tendiendo a infinito, tomemos en cada uno una recta $A$
con la mayor cantidad de puntos. Por [Exteriores y caídas](EXTERIORES_Y_CAIDAS.md),
EXCF1, por subsucesión la cantidad $e$ de exteriores es fija.
Por [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores)
es al menos seis.

Pongamos $s=k+2$ y recortemos cada peso por arriba a $s$.
Sean $n'$ la masa total recortada y $w'_L$ las masas de recta
recortadas. Para $m$ suficientemente grande, por EXCF, §2,
$$
                    \sum_L(w'_L-s)_+\le n'-s .
$$
Como $w'_A>s$, fuera de $A$ queda una suma de excesos de a lo sumo
$es$. Un exterior de máximo peso recortado determina con cada
centro una recta distinta. Por tanto para todos los centros salvo
a lo sumo $es$ la suma de su peso recortado y ese máximo es a lo
sumo $s$. Como los pesos son positivos y hay centros que cumplen
la desigualdad, el máximo es el verdadero máximo exterior $b<s$.
En la misma desigualdad los pesos de los centros tampoco fueron
recortados.

Tomamos una subsucesión con lista exterior fija y un peso $c$
con cantidad de centros tendiendo a infinito, donde
$$
                            c+b\le k+2.                              \tag{1}
$$
Los otros pesos de centros pueden no estar acotados.
Basta considerar el caso con al menos tres exteriores de peso
mayor que $c$ por [Sectores](SECTORES_CON_EXTERIORES_GRANDES.md),
SEG1. Si solo hay dos, una sola lista puede juntarlos, por la
unicidad de la recta de la pareja.

## 3. Aplicación

Para $c$ de uno a cinco la masa exterior fija y suficientes
centros de ese peso bastan. Se aplican las siguientes notas.

* Para uno, dos y tres respectivamente usamos
  [Pulsos](PULSOS_EN_LA_TIRA.md), PET1,
  [Centros de peso dos](CENTROS_DE_PESO_DOS.md), CPDO1, y
  [Centros de peso tres](CENTROS_DE_PESO_TRES.md), CPTRE1.
* Para cuatro, según haya o no algún exterior de peso menor que
  cuatro, usamos [MUTR1](MINIMOS_DE_UNO_A_TRES.md) o
  [CACR3](CILINDROS_DE_ANCHO_CORTO.md).
* Para cinco, con la misma división en cinco, usamos
  [PMQC1](PESOS_MENORES_QUE_CINCO.md) o
  [CCEG1](CENTROS_CINCO_EXTERIOR_GRANDE.md).

Para $k=14$ quedan $6\le c<b$ con $c+b\le16$.
Si $c=6$ los exteriores mayores que $c$ pesan de siete a diez.
Si $c=7$ pesan ocho o nueve. En cada caso tomamos tres de ellos.
Si hay dos distintos se eligen esos dos. Si los tres son iguales
se tienen tres copias. Por tanto se aplica
[Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE2,
también en las dos excepciones de la tabla. Esto descarta la
sucesión de contraejemplos y prueba CATOZ1. $\square$

En general (1) permite descartar toda subsucesión en la que
haya suficientes centros de alguno de los primeros cinco pesos,
o en la que la lista fija tenga una sublista como en AETE1
para el $c$ obtenido. Para $k=15$, por ejemplo, se agregan
los pares $(6,11),(7,10),(8,9)$. El último ya entra en AETE2.

## 4. Comprobación auxiliar

El [programa](control_catorce_caidas.py) comprueba las alternativas
numéricas del §3. No interviene en la demostración. Las pruebas
asistidas usadas por CATOZ1 son las de los resultados citados.
El [registro](catorce_caidas.log) se reproduce con aserciones activas.

~~~sh
python3 -B control_catorce_caidas.py | diff - catorce_caidas.log
~~~
