# Revisión de Tres caídas y pesos hasta tres con umbral absoluto de masa exterior

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y primera lectura

Revisé [Umbral absoluto para triples](UMBRAL_ABSOLUTO_PARA_TRIPLES.md), UA, como reducción a [Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md), DU, [Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md) y [Reserva de edades](RESERVA_DE_EDADES.md), RE. El control de RE corresponde a una revisión aparte. La hipótesis sin lazos deja al dual sin colazos. Si no se aplica Dos caídas tenemos $k>0$. Si no se aplica DU, su desigualdad en $K$ da $t>K/30000-1$. La notación de UA coincide con la de RE, incluidas las rectas de dos puntos en todas las sumas. Descontado un corte máximo queda suma a lo sumo $K$ y también $\delta\le K$. Con $0\le\tau\le K$ esto da la cota de $P$.

La primera alternativa de RE permite suponer $k<10^{12}K$. Para volver a invocar RE se necesitan los márgenes del §2 de UA. Verifiqué por separado los siguientes pasos.

* Cada pareja ordenada de triples fuera de las que están juntas en $A_*$ se cobra a una recta con $h_L(h_L-1)\le m c_L$. Esto da $t(t-1)\le m(m-1)+mK$. Se usa $t-1\ge t/2$ y $t+K\le31001t$.
* En las parejas cruzadas con $A$ se pierde a lo sumo una por punto exterior al omitir $A_*$. En una recta restante la cantidad de parejas con un triple exterior cuesta un corte por pareja. Con dobles exteriores hay a lo sumo $1+c_L$ por recta de masa al menos cinco. Con unitarios exteriores hay una por recta de masa cuatro y a lo sumo $2+c_L$ en las de masa superior.
* Al pasar de $m\ge t/62002$ a $e\le3\cdot10^9$ basta $K/(K/(31000\cdot62002)-1)\le3\cdot10^9$. La mejora $m-1\ge K/100000$ da enseguida $e\le100000$. En las cuentas de $z$ y $s$ se pueden reemplazar $k,\delta$ por $10^{12}K,K$ como cotas superiores.
* Para $a=|A|$ se tiene $F\ge v(a-1)$ y $W\le3a+2v$. La desigualdad $v(a-1)\ge20(3a+2v)$ equivale a $60/v+41/a\le1$, que vale ya al sustituir $v\ge K/2$, $a\ge K/100000$.

Obtenidos $s\ge10^{20}P$ y $F\ge20W$, se excluye $k\ge10^{12}P$ por A de RE. Luego se excluye $X\ge10^{20}P$ por B de RE.

## 2. Segunda lectura y contradicción final

De $X<10^{20}P$ se obtiene $Z\le u+X\le10^{21}u$ porque $P\le4K\le8u$. La suma $Z$ cobra las parejas ordenadas de unitarios con un factor a lo sumo $n$. El cruce con $E$ da una cuenta más fuerte al agregar la contribución de $E$ mismo. La estimación inicial $u-n\le2\cdot10^{42}$ alcanza para $n\ge u/2$, pues $u\ge K/2$. La segunda estimación de UA sigue al reutilizar $n(u-n)\le Z$.

Después de (3) la exclusión de un triple exterior usa $m-1$ rectas de corte positivo aparte de $A,E$. Cuando ya no hay triples exteriores, todos están en $A$, por lo que $\tau=0$. Se obtiene $P\le3+3\cdot10^{21}$. Para excluir un doble exterior se usa la cota de $k$ de (2), como consta en la segunda versión. Para excluir un unitario fuera de $E$ se usa la otra cota de (2), pues $n\ge K/4$.

Sugerí el cierre directo que se incorporó en la segunda versión. Si $A$ reúne todos los triples y dobles y $E$ todos los unitarios, las restantes rectas tienen masa a lo sumo cuatro. Solo hay dos rectas de masa al menos cinco. De ahí $\delta=5-w(A\cap E)\ge2$ y $k<0$, contradicción. La segunda lectura no dejó objeciones.

## 3. Control independiente

Escribí el [programa](revision_umbral_absoluto_para_triples/prueba.py) antes de leer el del autor. El [registro](revision_umbral_absoluto_para_triples/prueba.log) se reproduce desde su carpeta con Python 3.12 y las aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Usé tres configuraciones de puntos racionales y todas las asignaciones de pesos de uno a tres con al menos dos triples. Conté los subconjuntos independientes del dual por sus complementos generadores, distinguiendo borrados completos y parciales de cada clase. Convertí la cuenta a los últimos cinco coeficientes de $h$. Para $\delta\ge0$ y $k>0$ verifiqué las cuentas de incidencias, recorriendo los empates en la elección de $A$ y, cuando hay al menos dos unitarios, en la de $E$.

| Puntos | Rectas | Asignaciones | Con $\delta\ge0$ y $k>0$ | Pares $A,E$ distintos |
|---:|---:|---:|---:|---:|
| 8 | 18 | 5 281 | 3 750 | 15 052 |
| 8 | 16 | 5 281 | 3 965 | 14 206 |
| 7 | 21 | 1 611 | 756 | 2 100 |

En 19 configuraciones adicionales de dos rectas comprobé directamente la fórmula de $k<0$ mediante el vector $h$. Verifiqué también los márgenes numéricos con aritmética racional tras dividir por la potencia superior de $K$ y acotar $1/K$ por $10^{-55}$. Reproduje el registro del autor, con trece comparaciones polinómicas, 6 923 ejemplos aleatorios y 1 200 uniones de rectas con repeticiones. Las comprobaciones no intervienen en la reducción.
