# Hasta quince caídas para suficientes puntos

31 de diciembre de 2026. Prueba candidata asistida por cómputo.
Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema candidato QCC1.** Quitados los colazos de un matroide de
corrango tres, supongamos que el vector $h$ de independencia tiene a
lo sumo quince caídas estrictas. Si hay suficientes puntos en la
simplificación del dual de rango tres, el vector es una O-sucesión pura.
Los pesos son arbitrarios. El umbral queda sin explicitar.

La reducción de [Catorce caídas, §2](CATORCE_CAIDAS.md) se mantiene. Si hubiera
contraejemplos con $m$ tendiendo a infinito, EXCF1 y el caso de hasta
cinco exteriores permitirían fijar el número $e\ge 6$ de exteriores de
una recta con la mayor cantidad de puntos. El mismo recorte con $s=17$
daría, por subsucesión, pesos exteriores fijos, máximo exterior $b$ y
una cantidad divergente de centros de cierto peso $c$ con $c+b\le17$.
Por SEG1 se puede suponer que al menos tres exteriores son grandes,
es decir, de peso mayor que $c$. Los casos $c\le5$ se despachan por
[Catorce caídas, §3](CATORCE_CAIDAS.md). Queda $6\le c\le8$.

## 2. Cuatro sublistas nuevas para AETE1

Se amplía [Ampliar las edades, AETE2](AMPLIAR_EDADES_EN_TIRAS.md) con las parejas ordenadas
de anchos $g,t$ que siguen. No se exige una tercera copia para estas
parejas. Siguen vigentes las demás hipótesis de AETE1, en particular
que haya por lo menos tres grandes en la lista completa.

| $c$ | $g$ | $t$ | Bandas | Rango | Celdas |
|---|---|---|---|---|---|
| 6 | 8 | 11 | 11 | 10 | 10 032 |
| 6 | 11 | 11 | 11 | 10 | 11 352 |
| 7 | 9 | 10 | 10 | 9 | 10 640 |
| 7 | 10 | 10 | 10 | 9 | 11 620 |

Tomemos tres grandes ordenados $x\le y\le z$. Con $c=8$ todos valen
nueve, caso de AETE2. Para $c=6,7$ escribamos $d=17-c$. Si $y<d$,
AETE2 cubre $x,y$ salvo si $x=y=c+2$. En esa excepción basta la
tercera copia cuando $z=c+2$, y la pareja $x,z$ cuando $c+2<z<d$.
Si $x=y=c+2$ y $z=d$ se aplica la familia $(c,c+2,d)$.
Si $y=d$ se aplica $(c,d,d)$. Así se cubren las 46 ternas posibles
en total, 36 ya cubiertas y diez nuevas. AETE1 descarta los
contraejemplos de la subsucesión por tener suficientes centros de peso
$c$ para la lista exterior fija.

## 3. Certificado

El archivo [bandas_quince_caidas.txt](bandas_quince_caidas.txt) tiene el formato del §5 de
[Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md). Una línea contiene $c,g,t,0$ en decimal
y a continuación las máscaras hexadecimales de las filas de abajo
arriba. El bit de unidades señala la primera columna de la izquierda.
El ancho es $W=g+t$, la altura $H$ es múltiplo positivo de $c$ y la
edad máxima admisible es $B=c+t-2$.

Se parte de una pila ordinaria con las dos columnas al extremo derecho
y más de $B$ capas intactas en cada extremo. La primera capa ordinaria
encima de la banda basta para calcular todas las distancias hacia
arriba y a la derecha, pues cada marca ordinaria posterior tiene otra
en su misma abscisa en la primera capa. Para cada banda se verifican
por enumeración los triángulos de distancia menor que $c$, internos
y disjuntos, y la cota de edad. La fila inferior recupera el perfil
ordinario de distancias, de modo que ninguna fila de abajo cambia.
A la izquierda tampoco hay interferencia, pues se requieren al menos
$c$ pasos horizontales desde el borde contiguo y allí bastan $c-1$
verticales para llegar a una marca ordinaria.

Escribiendo $[i]=1+z+\cdots+z^{i-1}$, sea $q$ el histograma de la banda
menos $(H/c)[c]([g]+[t])$. Se verifica que la suma de sus entradas es
cero y $q_j=(j+1)q_0$ para $j<c$. Por ello basta tomar las $t-1$
coordenadas libres $0,c,\ldots,B-1$. Cada familia da una matriz de
$t$ filas y $t-1$ columnas. Los menores obtenidos al quitar una fila,
con signos alternados, son todos estrictamente del mismo signo.
En particular el rango es $t-1$ y hay una dependencia positiva entre
todas las filas. El opuesto de cada fila es combinación no negativa
de las demás. El cono es por tanto todo el espacio requerido en AETE1.
El retículo en la pareja no interviene. Esto prueba QCC1 con las
dependencias anteriores. $\square$

## 4. Reproducción

En esta carpeta se ejecuta lo siguiente con Python 3.10 o posterior.

~~~sh
python3 -B control_quince_caidas.py | diff - quince_caidas.log
~~~

El [control](control_quince_caidas.py) usa solo la biblioteca estándar.
Calcula distancias directas, comprueba contactos, áreas y separación y
evalúa determinantes por eliminación sobre fracciones exactas.
El [registro](quince_caidas.log) da las dependencias positivas
primitivas y el total de 43 644 celdas verificadas.

Para descubrir las bandas se optimizaron recorridos de retorno del
perfil ordinario con costes lineales. En los casos mayores se
restringieron las abscisas permitidas. Las restricciones, la selección
numérica por programación lineal y los límites dados a la búsqueda
solo intervienen en el descubrimiento del certificado.

Véase la [revisión independiente](REVISION_QUINCE_CAIDAS.md).
