# Revisión independiente de Dos pilas de saltos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé los §§1–4 de [Dos pilas de saltos](DOS_PILAS_DE_SALTOS.md) antes de consultar el programa del autor.

1. En una columna de altura $h$ la diferencia $a_{t-1}-a_t$ cuenta los grupos de tamaño al menos $t$. Para $1\le t\le h$ su mínimo es el número de grupos de tamaño al menos $h$, lo que coincide con el lado izquierdo de (1). Al agrupar columnas de base cero se conservan todas las entradas positivas. Los ceros de esas columnas no aportan partes a las escaleras.
2. El valor $\Phi_A(j)-j$ es el prefijo de sumas en la fila $n-1-j$, si $A$ es el estado de un prefijo. Al pasar del estado izquierdo al complemento del derecho se requieren exactamente $n-1-\Phi_{S_1\uplus S_2}(j)$ entradas. Las dos cuerdas del §2 dan la cota de coste indicada, incluido el caso $q=h$ en que se usa una sola cuerda. De (3) se sigue la no negatividad y la cota media suficiente para todos los prefijos de cargas. El paso final usa el lema binario del §3 de [Columnas de rayos](COLUMNAS_RAYOS.md).
3. En el caso ocupado de §3, tras disparar una vez en cada posición de $(L,R)$ se añaden los extremos con la excepción de cero y se sustrae una ficha de cada extremo interior. Si ambos extremos interiores coinciden se sustraen dos fichas de ese sitio, donde estaban la ficha original y la nueva. Si el centro de la inserción era interior estricto al intervalo menor, se repite el procedimiento. El sitio final que se vacía es $L+R-a$. En un disparo en $u$, la diferencia entre $\Phi(u-1)$ y $\Phi(u)$ antes del disparo es la multiplicidad de $u$ menos uno. Así ambos valores quedan entre los extremos previos de ese par. También se cumple en $u=1$ al omitir la ficha que cae a cero.
4. Para $4j<n$ la cota (4) se obtiene usando el extremo $x$ o el reflejado $n/2-x$ y en el intervalo central la cota $2j$. Cuando $n$ es impar se suman $2Mj+j=nj$ unidades. Cuando es par se suman $2Mj+2(j-\mathbf 1_{\{j\text{ impar}\}})\le nj$. Para $4j\ge n$, el exceso positivo sobre la primera parte de (5) está acotado por el techo triangular indicado. Al sumar sobre la paridad prescrita, si $n$ es impar se compensa exactamente la corrección $1/4-\epsilon$ del primer sumando para $L\ge0$. Si $n$ es par y aparece un exceso positivo de uno, $2j-n/2$ vale al menos uno. Los casos de $L<0$ no necesitan ese sumando.

Sugerí precisar en el §3 que se cuentan los huecos del intervalo cerrado entre dos saltos consecutivos, sin incluir los valores auxiliares de los extremos de la sucesión.

## Control independiente

Escribí el [programa propio](revision_dos_pilas_de_saltos/disparos.py) y su [registro](revision_dos_pilas_de_saltos/disparos.log) antes de consultar el control del autor.

- Para $3\le n\le12$ enumeré las columnas no binarias mediante todas las particiones enteras de $n$ con parte mayor al menos tres. Formé las listas que admiten (1), incluida la vacía, y los pares no ordenados de listas, con repetición.
- Para cada inserción comparé la fórmula cerrada de los huecos con la estabilización que dispara siempre en el mayor sitio con dos o más fichas. La diferencia de los perfiles contiene las entradas prescritas con sus multiplicidades. Para cada par de listas comprobé la implicación de (2) a (3). Cuando valía (3) comprobé la conservación de las cotas, las demandas por fila y las desigualdades para cualquier reparto de cargas binarias mediante la cota de prefijo $\min(t\lfloor n/2\rfloor,\sum d_r)$.
- Para $3\le n\le80$ y cada $j$ examiné cada $x$ posible del §4 y todos sus $y$ admitidos, incluida la opción de omitir esa columna. Sumé por separado los peores términos de las dos cotas de (3). Las desigualdades se cumplieron en los 3237 pares $(n,j)$. En estos tamaños también probé las dos listas alternadas usando todos los $x$ con $y$ mínimo y luego con $y$ máximo.
- En total quedaron 29 270 pares de listas con (2) y 101 588 con (3) fuera de (2). En las inserciones hubo 7612 disparos. Estos perfiles numéricos no presuponen realizabilidad. El programa verifica los extremos de las pilas y las condiciones del lema binario. El control del autor construye también el tramo intermedio.

## Segunda vuelta

La precisión sobre los huecos quedó incorporada. Verifiqué el §5 y el programa del autor. La enumeración para $x$ distintos hasta 14 puntos da 3476 listas y el muestreo adicional ensambla 615 tablas. Las cotas se controlan por tramos de $y$ de pendiente constante. Reproduje ambos registros. Sin objeciones pendientes.
