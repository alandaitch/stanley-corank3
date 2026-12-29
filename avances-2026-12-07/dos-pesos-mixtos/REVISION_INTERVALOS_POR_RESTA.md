# Revisión de Intervalos por resta de filas

29 de diciembre de 2026. Otra instancia de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## Primera lectura

Con $r\ge5$, la cota $2K>3r-4$ implica $K\ge r+1$. Comprobé que
esta última basta para garantizar coeficientes exteriores no negativos
y que la única igualdad pendiente en la diagonal tiene $K=r+1$.
Si el coeficiente repetido estuviera fuera de la fuente de $B$, se
violaría ya (1) de Integridad con cuatro exteriores. Si hay un coeficiente
unitario fuera, la recta con el repetido tiene el efecto descrito en el §2.

En el §3 la familia $\mathcal Y$ es independiente del índice inicial
cuando el punto $x$ y las columnas $k,j$ están fijas. La cota $e\ge a+1$
obliga a que exista el punto $y$ de patrón $100$ fuera de $U$. El caso
$\gamma_k=0$ de (3) requiere que la unidad fuera de $U$ de la columna
media sea distinta de $y$. Esto se sigue del propio patrón.
Cuando $|\mathcal Y_0|=1$, la identidad $a=r-Q_j$ muestra que el conjunto
de puntos de patrón $100$ se determina por la última columna.
En los otros casos dos rectas de la subfamilia bastan para fijar $y$.
La ausencia de huecos en $y$ se deduce de que todo punto con hueco está
en $U$ y este punto está fuera.

## Control propio

Antes de ver el código de autor hice y ejecuté
[el control](revision_intervalos_por_resta/prueba.py).
El [registro](revision_intervalos_por_resta/prueba.log) incluye multiconjuntos
de triples binarios para $5\le r\le11$. El control combina las opciones de
patrones fuera de $U$, los dos valores de $\gamma_k$ y los números de rectas
compatibles con las cotas. Retuvo 2898 combinaciones, de las cuales 953
soportaban la desigualdad necesaria para un inicio anterior. Todas estas
últimas satisfacen $2K\le3r-4$ para todo $K\le Q_j+e$.
El control también ensaya 3003 restas de filas binarias hasta longitud trece.
En cada caso queda un intervalo. Los controles de autor usan en cambio
aritmética lineal en Z3, familias de parejas y filas hasta longitud once.

## Segunda lectura

Repasé el uso simultáneo de las dos cotas en el §5. Las rectas que pasan
por $y$ dan pasos anteriores al primer uno de $x$ y el destino $x$ da
una unidad en la cuenta de cada uno en la columna inicial. La suma de
las cotas excluye exactamente el inicio estrictamente anterior bajo la
hipótesis enunciada. Las filas que se restan no son modificadas y la
corrección de la fila adicional solo las usa a ellas entre las filas
exteriores. Sin objeciones pendientes. La prueba candidata es a mano.
