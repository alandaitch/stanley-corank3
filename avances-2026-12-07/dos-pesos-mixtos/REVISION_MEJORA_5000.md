# Revisión de la cota de cinco mil unitarios

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Alcance

Revisé [Mejora a cinco mil](MEJORA_5000.md) frente a [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md), que llamo TC, y [Tres pesos](TRES_PESOS_DOS_CAIDAS.md), que llamo TP. En dos lecturas no encontré brechas en la reducción del umbral ni en el uso de los resultados anteriores. En el corolario trabajé sobre [Seis o siete exteriores](SEIS_Y_SIETE_EXTERIORES_DOS_CAIDAS.md), §5, sin repetir los cómputos históricos del proyecto. El refuerzo a cinco mil para triples de rango tres en [Revisión de tres pesos](REVISION_TRES_PESOS_DOS_CAIDAS.md), §§2–3, es anterior y de esta misma instancia. La presente verificación independiente concierne a los cambios para triples de rango hasta dos y al enlace del corolario.

## 2. Criterio y retiradas

Al recortar $L_0$ en el número de ternas de filas, ninguna franja necesaria pierde su lugar. En ese caso se admite el conjunto completo de ternas, cuya capacidad alcanza por (3) de TP y la pérdida de a lo sumo $5W$ de TC. Si no se recorta se conserva la prueba por la capacidad media. La estimación $33L_0+23W\le34W$ sirve en ambos casos. La desigualdad $24p\le D$ admite igualdad, porque con $y=0$ simplemente se omiten las franjas. Para $t\ge2$ se usa que $D\ge K$.

Con uno o dos triples la holgura antigua permanece disponible si $K\ge200$ y $\Lambda\ge80W$. En la rama de holgura menor, $8\cdot489<u-489$ da $k<W/8$ a partir de $v\le488$. Si $F_1<7W$ y fallara la retirada, tendríamos $k\le23$ y $W\le u+451$. Pero $8(u-20)-253>7(u+451)$ para $u\ge5000$. Tras retirar un doble, la recta elegida sigue siendo la única de masa máxima y la única que contiene más unitarios. Por ello el intervalo puede conservarse en el extremo en la inducción.

Para $t>v+10$ hay $t\ge11$ y $\alpha=0$. Los triples que no se pueden quitar por las demás rectas son a lo sumo $v+4$, más uno posible en la intersección de las dos rectas distinguidas. Las otras rectas conservan al menos nueve triples fuera. La cota convexa de (3) se comprueba en los extremos por $2v+17\le3v+32$ y $2(v+4)/(v+8)\le2$.

## 3. Estimaciones sobre unitarios

En el recuento de pares por ambos lados de $A$, para masa al menos cuatro y sin triples el lado derecho por recta es $u_L-1+b_L/2$. Es no negativo aunque no haya unitarios. Si la recta contiene un único unitario de $A$, domina el número de los que quedan fuera. La suma de las correcciones de la identidad de TP, §5, es $(t-1)\alpha$ dado que $I=b_P+t\alpha$ y $\tau=0$. Así se justifica (4).

En $v\ge1000$, de $\Lambda<34W$ saldría $W<(4u+36)/(1-0{,}136)<4{,}65u$, incompatible con $\Lambda\ge164u$. En $120\le v<1000$ y $A\ne P$ la cota análoga es $W<1{,}61u/(1-170/u)<1{,}67u$, incompatible con $\Lambda\ge61u$. Para $v\le119$ y $b_P\ge100$ la comparación en el extremo da $0{,}48u\cdot96\ge34(1{,}08u+200)$ y la pendiente en $b_P$ aumenta la diferencia.

Si $A=P$ con $v<1000$, se tiene $u-3v-10\ge0{,}39u$ y $u-v-1\ge0{,}79u$. Usando $s\ge8$, $v\ge4$, se cubren $2W+8k$ con las cotas de (3) y $k\le3v$. En la rama de franjas, de $-g\le ts\le tk$ se deduce la altura necesaria.

En el §6, $h\le v+103$ da $z\le460$. Para $z\ge3$, las sustituciones indicadas dan, respectivamente, las cotas superiores
$$
 \frac{3z^2}{2}+\frac{113z}{2}+436,\qquad
 \frac{9z^2}{4}+60z+360.
$$
Ambas caben en los polinomios usados allí. Los mínimos de los márgenes cóncavos sobre $[3,460]$ son positivos. Para $z=1,2$ se mantiene $k^2+7k\le1548$. La cota $1772$ alcanza cuando $v=0$, y con $v=1$ alcanza $5000-20-722$. Para $z=0$ se conservan las hipótesis de TC, §4.4.

## 4. Comprobaciones

Escribí el [control independiente](revision_mejora_5000/prueba.py) antes de leer el programa del autor. El [registro](revision_mejora_5000/prueba.log) recoge las dos ramas de la cota de franjas, el conteo local por recta y las cotas numéricas de los §§3–6. Se usaron también parámetros artificiales. No se afirma su realizabilidad.

En la segunda lectura ejecuté ambos controles con Python 3.12.16 y aserciones activas. Se reprodujeron los dos registros. Estos cálculos no intervienen en la prueba a mano.
