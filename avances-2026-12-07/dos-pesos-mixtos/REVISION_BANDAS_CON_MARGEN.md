# Revisión independiente de la tolerancia en las bandas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [BANDAS_CON_MARGEN](BANDAS_CON_MARGEN.md), tomando $8z<\epsilon$ al elegir las constantes. Revisé a mano las dos variantes y el uso de [PARES_PROPORCIONALES](PARES_PROPORCIONALES.md) y [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md). El dictamen se limita al lema de tablas.

## 1. Márgenes continuos

Se tiene $U\le\mu/4$ y $U\le3\tau/4$. Por tanto $\mu/2-U\ge\mu/4$ y $\tau-U\ge\tau/4$. Además $1-\theta\ge\sigma/\mu\ge1/3$. Con $q\le3/8$ en $I$, las fórmulas quedan $a=\theta$ y $d=(1-\theta)q/(1-q)$. Dan los márgenes de (3). En todo el interior recortado, para las columnas de $C$ el límite $\tau=0$ mantiene $\rho\le\mu\le1/2$. Allí $q/(1-q)$ sigue en el interior del intervalo unitario. Esto permite elegir el margen del ajuste de filas sin usar $\eta$.

## 2. Bandas extremas y bordes

El total de columnas satisface $n/8\le p\le n/(2\eta)$. El número de controles se fija antes de tomar el límite en $n$. Las desviaciones de las sumas de variables independientes acotadas son simultáneamente $o(n)$ para cada $\eta$ fijo. El error sistemático de tamaño $O(p/M+p/R)$ puede hacerse menor que cualquier múltiplo fijo de $n$ después de elegir $\eta$.

En la banda inicial $k_r/W\le2\epsilon+8z+o(1)$. Conviene elegir $8z<\epsilon$ con desigualdad estricta porque el primer borde admite un desplazamiento $o(n)$ de cualquier signo. En la final, la holgura inferior de una columna de $C$ en la clase media es al menos $\rho(1-\epsilon)$ antes del error de malla. En la clase superior es al menos $3(1-\epsilon)/2-1$. La primera clase no toca $C$. Para el máximo, en la clase media se gana al menos $w_i/10$ en esperanza y también al menos $1-2\mu_i$. Bajo (1) una de esas dos cotas da una constante positiva en $C$. La clase superior en $C$ gana al menos $2\rho$. Sin (1), la probabilidad de cumplir la suma de la clase media es al menos $1/10$ por el argumento de exceso acotado. Se puede imponer junto con los controles de probabilidad tendiente a uno. Allí se usa el tope $k_r\le2W$.

En el primer borde el máximo entero es $p$ y la holgura inferior ideal es $W\epsilon$. En las transiciones interiores las columnas sin doses admiten un máximo de uno frente a un objetivo individual de a lo sumo $(1+\epsilon/4)(1-\epsilon)$. Para las otras el máximo medio es $1+q$ frente a $2q$. En el último borde, el mínimo cuenta las bases anteriores de la primera clase y todas las de la tercera. La primera clase aporta a ese mínimo en promedio $\mu_i(1-\epsilon)$ y admite un máximo entero de uno. Su objetivo es a lo sumo $\rho$. Los topes fraccionales de la banda final se usan solo en las filas ordinarias. Las repeticiones de las filas de borde no los necesitan.

## 3. Dependencias en los ajustes

En cada fila interior se ajustan al menos $\rho\epsilon n/2$ posiciones de base cero en $C$. El error necesario es a lo sumo $zn+O(p/M+p/R)+o(n)$ con margen, y sin margen se absorbe el primer término en el último. Dado $\epsilon$, se puede elegir $z$ pequeño en función de $\rho,\epsilon$ y del margen de $d$ en $C$. Se cumple a la vez la cota de ajuste $\epsilon$. El coste por columna es a lo sumo $(\epsilon/\rho)\mu_i n$ y no introduce doses.

Para contar los errores de ceros se puede contar el complemento. En los extremos las dosis de entrada positiva son $O_\rho(\mu_i)$ por fila. Las de dos son $O(\tau_i)$. En las repeticiones de borde, $bN$ es constante tras fijar la malla. Los doses están excluidos si $\tau_i<\epsilon/12$. De lo contrario $bN=o(\tau_i n)$ uniformemente. Análogamente $bN=o(\mu_i n)$. En el interior la aproximación de $f_i/\tau_i$ para $\tau_i<\epsilon/12$ solo usa el término lineal de pendiente $\theta_i\mu_i/\tau_i\le6$. El redondeo de los turnos cuesta a lo sumo $12\tau_i/(R\eta)$ en promedio, aparte del error de longitudes que tiende a cero tras dividir por $\tau_i$ con $\eta$ fijo. Basta reducir estos errores a $\epsilon\tau_i$ y a $\epsilon\eta$ en los ceros. La malla depende de $\eta$, pero los factores de (4) son independientes de él y de $\epsilon$.

En $J$ hay en cada columna al menos $\mu_i n/64$ bases uno y $n/20$ bases cero. Antes del redondeo sirven $\mu_i n/32$ y $5n/64$. La corrección de doses es de orden $O_\rho(\epsilon)\tau_i/\mu_i$ y la de ceros de orden $O_\rho(\epsilon)\mu_i$. Los márgenes de (2) y (3) permiten ambas. En una fila de $J$ el número de bases uno es a lo sumo $3W/8$ más los errores de malla y concentración. En particular es menor que $n$. Para las bases cero basta sumar los $\mu_i$. Por ello el exceso de fila está acotado por $O_\rho(\epsilon)n$ sin multiplicar por $p/n$. Cada pareja de filas comparte al menos $|C|/4$ bases cero en $C$ salvo esos errores. Con el mínimo $\rho n/5$ la última transferencia cuesta $O_\rho(\epsilon)$ por entrada y cabe porque en $C$ vale $\mu_i\ge\rho$. Su suma en cada fila es el opuesto del exceso y conserva las sumas residuales por columna y base.

Así se pueden elegir primero $\epsilon$ y después $z$ solo en función de $\rho$. Solo la malla, $b$ y el índice inicial precisan conocer $\eta$.

## 4. Orden y redondeo

El ajuste por fila interior usa un único vector indicador por banda. Las correcciones posteriores, incluidas las transferencias, son constantes por banda ordinaria y columna. También en los extremos alcanza un vector fijo y una dirección. Quedan a lo sumo $3N$ vectores contando las repeticiones. Se aplica la cota $12(6N+1)$ al error de prefijo. Su doble es menor que $b/3$. Las filas fijas de borde son enteras. Al descontarlas las sumas residuales por base son enteras y las cotas de prefijos siguen las de BR, §6. Los máximos fraccionales especiales ya no se exigen al redondear. El flujo y la suavización conservan las cantidades pedidas. La aproximación lineal con error $zn$ no se vuelve a usar en esta etapa.
