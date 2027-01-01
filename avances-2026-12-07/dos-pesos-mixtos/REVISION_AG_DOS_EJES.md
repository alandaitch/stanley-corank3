# Revisión a mano de los dos testigos del plano afín

19 de diciembre de 2026. Revisión por IA, Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Dos ejes en el plano afín](AG_DOS_EJES.md). Revisé ambas construcciones a mano sin consultar los códigos de sus autores. El borrador anterior de Tres bandas fue mío. Aquí reviso la aplicación de esa nota y la nueva comparación de métodos.

## Ronda 1. Pilas y cambios de coordenada

Los pares de cada fila se obtienen tomando las ternas que contienen al centro y dos puntos ya insertados. En el primer orden, las filas que cierran ternas son $7,1,6,2$ y las parejas respectivas son $05$, $38$, $03,15,78$ y $37,58,01$. En el segundo orden las filas son $1,2,8,0$ y las parejas son $56$, $37$, $67,13,25$ y $12,36,57$. Cada lista agota las ocho ternas sin el punto 4.

Resté los prefijos de las tablas para verificar los avances. En el primer orden los dos últimos se reducen a $[758]-[0]$ y $[786]-[01]$. Dan $2T-10M-1$ y $2T-20M-1$, positivos y menores que $a_6$. De los avances anteriores los únicos con resta son $a_7-a_3$, $a_3-a_5$ y $a_1+a_3-a_7$. Los dos últimos valen $2$ y $16M+2$ en la ventana de $a_1$.

En el segundo orden los avances de la fila 2 son $[67]-a_1,a_6,a_6-a_5$. La doble cota para $[67]$ y las desigualdades $a_5\le a_6\le a_2$ los cubren. En la fila 8 las diferencias son $[12]-[67]$ y $a_2-a_7$. Sus ventanas son exactamente las dos cotas correspondientes de (2). El paso desde 1 exige $[56]\le a_1$. Las demás diferencias son cero o el ancho de la ventana. Estas comprobaciones admiten los empates de (2) y no acotan $a_0,a_3$.

## Ronda 2. Cortes de los dos ejes

En ambas pilas la sección exacta de la fila de $p$ comienza en $x=X_p-a_p$. Los cortes se leen con sus cotas superiores excluidas. Este detalle importa al comprobar las ausencias.

En el primer orden se usa $[08]=[057]$ por $a_8=[57]$. Las tres partes positivas en $x$ valen $6T+30M,4T+20M+2,4T+16M$. La primera está en el inicio de la fila 7. Las otras dos están en la fila 1 porque entre la menor y la mayor solo hay $[35]<a_1$. El mayor sufijo de la fila 7 es $[38]$ y el mayor prefijo de la fila 1 es $[057]$. En la fila 2 se tiene exactamente $s_3-[37586]=[01]-a_6>0$. La desigualdad $[67]\le[01]$ usada en la nota basta también. El vértice positivo de la primera banda es el de la caja del corte $057\mid38$ de la fila 1.

En el segundo orden las tres partes positivas en $x$ son precisamente las masas que siguen a los centros $1,3,2$, respectivamente. En la fila 1 el sufijo máximo es $a_7\le a_6\le[56]$. En la fila 3 solo el corte tras $175$ tiene prefijo estrictamente mayor que $[17]$, con sufijo $a_6$. En las filas 2 y 0 los prefijos máximos son $[1375]$ y $[123657]$. Coinciden con las alturas iniciales de las bandas correspondientes. Los dos vértices requeridos por la inserción son los de las cajas de $17\mid56$ y $1375\mid6$, incluidas sus coordenadas en $x$. Las sumas de partes se verifican por partición literal de las letras restantes.

## Ronda 3. Las seis proyecciones

En la referencia $D=12T+50M+3$. Los intervalos de la nota están entre las sumas que toman respectivamente cero y una, una y dos, dos y tres partes grandes. Los extremos de los tres huecos son
$$
 (4M+2,4T+14M),\quad (4T+20M+3,8T+30M),\quad
 (8T+36M+3,12T+46M+1).
$$
Las tres cajas del primer testigo salen de $37\mid58601$, $0\mid35$ y de nuevo $37\mid58601$. Las del segundo salen de $12\mid36578$, $56\mid7$ y $5\mid7$. Los espesores que intervienen incluyen el peso del propio centro. Para cada intervalo cerrado $[u,D-v]$, estas son las distancias a los bordes izquierdo y derecho del hueco que lo contiene, en orden de la tabla original.

| Fila de la tabla | Margen izquierdo | Margen derecho |
|---|---|---|
| 1 | $2T-2M$ | $2M-2$ |
| 2 | $2T+10M-1$ | $2T-4M-3$ |
| 3 | $2M-2$ | $2T+6M-2$ |
| 4 | $4M-3$ | $2T-8M-1$ |
| 5 | $6M$ | $2T+4M-2$ |
| 6 | $2T+12M$ | $2T-4M-2$ |

Son positivos para $M\ge100$. La falta de corte impide cubrir la esquina $(u-1,v-1)$ y por tanto el rectángulo. La inversión del orden de los rayos cubre la otra orientación de cada par de ejes. Es una obstrucción a las escaleras de la contracción en el certificado indicado.

## Ronda 4. Perturbaciones y recuento

La imposibilidad de terminar en el 4 se aplica a estos ocho pesos porque la última ventana depende del centro penúltimo. En la referencia se duplicaron los pesos y se aumentó una sola unidad en el punto 0. En cada comparación, incluida la cota superior de una ventana, ambos lados son sumas de subconjuntos sin repeticiones. En consecuencia una desigualdad imposible con margen entero uno en los pesos originales conserva margen al menos uno en la referencia. Los márgenes de (2) también son estrictos allí. Tras escalar por $L$ y perturbar como en (1) el error es estrictamente menor que $L$, de modo que persisten los signos estrictos utilizados en la segunda construcción, en sus tres proyecciones y en la imposibilidad del último punto. La primera construcción no requiere actualización al cono abierto.

El recuento adicional puede verificarse sin programa. Para cada uno de los ocho penúltimos centros, sus cuatro bloques y los cuatro del 4 admiten $24^2$ órdenes. De los siete antepenúltimos posibles, uno forma terna con ese penúltimo centro y el 4. Al retirarlos de su palabra pierde una pareja completa y quedan tres bloques. Para los otros seis quedan dos parejas y dos sueltas. Resultan $8\cdot24^2(6+6\cdot24)=691\,200$ elecciones.

También se comprueba la regla de signos de los 256 subconjuntos. Toda diferencia tiene forma $2dM^2+vM+c$ con $d$ entero, $|v|\le50$ y $|c|\le3$. Para $d\ne0$ el signo en 100 es el de $d$, al igual que el de $400d+v$. Para $d=0,v\ne0$ manda $v$. De ahí la afirmación sobre los coeficientes en $M-100$ y las identidades en caso de empate. Este recuento y esta comprobación aritmética no dependen del programa de los autores.
