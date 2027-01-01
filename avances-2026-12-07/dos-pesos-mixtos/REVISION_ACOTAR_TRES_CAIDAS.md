# Revisión de la reducción finita para tres caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Acotar tres caídas](ACOTAR_TRES_CAIDAS.md), AT, como síntesis de resultados anteriores. Comprobé las hipótesis y conclusiones enlazadas. Esta revisión toma esos resultados como antecedentes con el alcance y las dependencias indicados en cada uno.

El retiro de colazos conserva el corrango. El dual restante no tiene lazos. Si $r\le2$ se cumple la condición de [Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md). Para rangos mayores el orden de signos de [Diferencias](DIFERENCIAS.md), §2, impide la recuperación después del primer descenso y justifica ambas equivalencias con el recuento de descensos. Con $k>0$ se tiene $r\ge3$. En presencia de un peso al menos cinco se puede usar $z=5$ y el recorte en la fórmula de diferencias. Una recta que tuviera peso superior a cinco seguiría superando cinco tras el recorte, pues contiene dos o más puntos. Esto deja exactamente la condición de [Tiras de dos columnas](TIRAS_DE_DOS_COLUMNAS.md).

Las cuatro igualdades de (3) salen de [Columnas](COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md), §2, con $3h_r-h_{r-1}=2T-J$. En la cota de $H$ se resta a lo sumo $W(B+1)/2$. Si $B>0$ hay $K$ unidades de masa, y a lo sumo $K$ puntos, fuera de la recta máxima. El [resultado para cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores) admite pesos arbitrarios. Si $B=0$ se tiene $K=W\ge1$, por lo que ni (2) ni (4) son posibles con $K\le5$.

## 2. Segunda lectura

En el §3 de AT, [Densidad](TRES_CAIDAS_POR_DENSIDAD.md) permite $K\ge2\,200\,000\,000$ con algún triple. Sin triples, [Dos diagonales sin triples](DOS_DIAGONALES_SIN_TRIPLES.md) admite $K\ge256$ con al menos tres unitarios y con ambos signos ya establecidos. Para los demás bastan dos puntos distinguidos y peso común dos en [Tres colas](TRES_COLAS.md).

En la otra rama de (4), con $K\ge6$, [Mezclas](MEZCLAS_EN_RECTAS_LARGAS.md) incluye la igualdad $k=10^6K^2$. El intervalo abierto restante con exteriores de peso común se reparte entre [Bandas](BANDAS_CON_EDADES_HASTA_DOS.md) y [Exteriores dobles](EXTERIORES_DOBLES_Y_RECTAS_LARGAS.md). En el límite $V=H/16$ con exteriores dobles rige la segunda nota porque su número de rectas de masa cuatro es al menos $V$. Si $K$ es menor que doce quedan a lo sumo cinco puntos externos por paridad. El §3 demuestra (4) con sus propios umbrales.

En el §4 verifiqué las tres alternativas de [Ajustes](AJUSTES_CON_MUCHAS_INCIDENCIAS.md). Fuera de ellas las desigualdades débiles usadas por AT bastan para las dos ramas. En [Pocas incidencias](POCAS_INCIDENCIAS_Y_CUADRUPLES.md) se permite $c=10^{12}$ y $K\ge10^{40}$ implica $K\ge50c$. También directamente $27F+17k\le27H/100+34cH/W\le99H/100$. Para $W\ge10^{25}K^4$ la versión de [Cuatro y exteriores mixtos](CUATRO_Y_EXTERIORES_MIXTOS.md) incluye exteriores uniformes.

En el complemento de (2) se tiene $W<10^{25}(10^{40})^4=10^{185}$. La conversión a $n$ es válida con los colazos retirados. Cada conjunto de maximales propuesto para una O-sucesión pura de último grado $r$ y $h_1\le3$ usa a lo sumo tres variables. Por tanto cada ensayo individual es finito. El tamaño de la cota global no da una verificación práctica del intervalo. Tras dos lecturas no quedan objeciones a la síntesis.

## 3. Control independiente

Escribí el [programa](revision_acotar_tres_caidas/prueba.py) antes de leer el del autor. Para reproducir su [registro](revision_acotar_tres_caidas/prueba.log) desde la carpeta del programa, con Python 3 y las aserciones activas, ejecutar

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Para calcular $h$ se recorren clases en orden descendente. Los complementos de los independientes del dual generan $N$. Se acepta la primera copia de una clase presente cuando eleva el rango. Si se aceptaron $k,j,i$ con $k>j>i$, todas las demás clases por encima de $j$ están ausentes. Entre $j$ e $i$ solo se permiten las de la recta de $j,k$. Por debajo de $i$ las elecciones son libres. Esta regla particiona los conjuntos generadores.

Para cada elemento en el generador se usa el factor $1-t$ y para cada elemento ausente el factor $t$, dividiendo el producto total por $(1-t)^3$. En las clases libres los factores suman uno. De cada clase aceptada sale $1-t^{a_p}$ al exigir al menos una copia. Queda pues
$$
                  t^d[a_i][a_j][a_k],\qquad
 [a]=1+\cdots+t^{a-1},
$$
donde $d$ es el peso conjunto de las clases forzadas a estar ausentes. Esto da $h$ directamente.

Se enumeran las simplificaciones de rango tres de tres a seis puntos hasta isomorfismo mediante conjuntos de rectas largas sin parejas repetidas y todas las parejas que falten. Se agregan el plano de Fano y la geometría que resulta de deshacer una de sus rectas en tres parejas. Los máximos pesos ensayados son seis hasta cinco puntos, cuatro en seis puntos y tres en siete puntos. Se contrastaron las condiciones de signos y las identidades pertinentes en 75 150 expansiones, de las que 20 590 tienen tres caídas exactas. En las cuatro geometrías comunes resultan 2 361 de 13 384 expansiones, como en AT. El programa también contrasta los umbrales en 68 pares de frontera sujetos a (2). Reproduje el registro del autor. Estos ensayos son auxiliares y no vuelven a ejecutar los barridos históricos ni revisan de nuevo las pruebas de los antecedentes.
