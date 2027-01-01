# Dos tramos activos a la vez y cuatro centros auxiliares

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Geometría y datos de las filas

En [Dos auxiliares](DOS_AUXILIARES.md) se pide una separación entre tramos consecutivos y se controla la variación de la masa adherida a todos los tramos retirados. Aquí mantenemos activos dos tramos, uno desde cada extremo. Las masas adheridas a los tramos retirados pueden variar arbitrariamente. La nueva condición de variación se refiere a cada tramo mientras está activo. Damos también una forma de usar la masa ordinaria disponible para compensar variaciones mayores.

Tomamos la geometría y la entrada de [Masa media por centro](MEDIA_POR_CENTRO.md), abreviado MC. En un matroide simple de rango tres con pesos enteros positivos hay una base no vacía $Q$ y una lista de centros sin tres colineales. Dividimos los pesos por la máxima masa $K$ de un grupo de $Q$ en las rectas de un centro, contando también las sueltas. En adelante se usan esas unidades. Un bloque ordinario es un grupo de $Q$ sin centro anterior en su recta. Cada bloque con centro aporta un centro y eventualmente un grupo de $Q$ adherido de masa a lo sumo uno. Se exige la entrada de MC, §2, para el orden abajo indicado. En particular sirve una base uniforme con grupos de una o dos letras en la fila inicial.

El orden de los centros se compone de cuatro auxiliares, los tramos no vacíos $T_1,\ldots,T_s$ con $s\ge1$, y un centro final de peso libre. Los cuatro auxiliares se ordenan por peso creciente y se agrupan en dos pares, uno por cada lado físico de la palabra. Denotamos sus pesos por $J<H$ cuando se trata de un lado cualquiera. Los demás centros salvo el final van por peso no decreciente.

Llamamos fila $j$ a la palabra **inmediatamente posterior** a incorporar la $j$-ésima letra de la concatenación de los tramos. En particular, la fila $j$ tiene esa letra en su palabra. Si ésta pertenece a $T_i$, los tramos activos de la fila son $T_i$ y, si existe, $T_{i-1}$. Los tramos impares usan el primer lado y los pares el segundo, de modo que cada tramo conserva su lado en todo su período de actividad. Para un tramo activo $V$ escribimos

- $m_j(V)$ para su cantidad de letras presentes,
- $q_j(V)$ para la masa de los grupos de $Q$ adheridos a esas letras.

Sea $U_j$ la masa total de bloques ordinarios de la fila, sin incluir ningún grupo adherido. Se tiene $q_j(V)\le m_j(V)$.

## 2. Resultado

Sean $\sigma\ge0$ y $L\ge1$, y pongamos $C=3\sigma+L+7$.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura si se cumplen las condiciones siguientes.

1. Los auxiliares tienen pesos consecutivos en su orden separados en al menos uno. En cada par, $\min(J,H-J)\ge C+1$. El mínimo peso de los tramos es por lo menos uno más que el mayor peso auxiliar.
2. El ancho de cada tramo es a lo sumo $\sigma$. Para $i+2\le s$ se cumple $\min w(T_{i+2})\ge \max w(T_i)+1$.
3. Para cada tramo $V$ durante su actividad,
$$
 |q_j(V)-q_{j-1}(V)|\le L                                          \tag{1}
$$
cuando ambas filas pertenecen a ese período.

La segunda condición puede conseguirse para **cualquier lista** de los pesos de los tramos tomando $\sigma=1$ y agrupando por intervalos $[a+i,a+i+1)$ con $i$ entero a partir del mínimo $a$. Se omiten los intervalos vacíos. En efecto, dos tramos con al menos uno intermedio ocupan intervalos de índices distantes al menos dos. No hay requisito de separación para los tramos contiguos. No se acotan la dispersión global, el tamaño de cada tramo ni las propias masas $q_j(V)$.

**Variante de (1).** Basta que, para cada tramo activo, existan números $z_j(V)$ con
$$
 q_j(V)\le z_j(V)\le m_j(V),\qquad
 \sum_{V\ {\rm activo}}(z_j(V)-q_j(V))\le U_j,\qquad
 |z_j(V)-z_{j-1}(V)|\le L,                                       \tag{2}
$$
con la misma convención de dos filas activas para la última desigualdad. Se reconoce por una fórmula sin búsqueda. En efecto, el menor perfil que domina $q$ y tiene esa cota de cambio es
$$
 z_j(V)=\max_{k:\ V\ {\rm activo\ en}\ k}
        \big(q_k(V)-L|k-j|\big).
$$
La necesidad se sigue sumando las cotas de cambio y la suficiencia individual de la desigualdad triangular. Para este perfil $z_j(V)\le m_j(V)$, porque $q_k(V)\le m_k(V)$ y la cantidad de letras del tramo cambia a lo sumo en uno por paso. Solo resta comprobar la desigualdad de la suma. Para (1) se puede tomar directamente $z=q$.

## 3. Regla en cada lado

Una fila en cada lado físico se lee desde su borde exterior hacia el interior. Si hay un tramo activo de ese lado, su sector consta de un primer auxiliar, la lista de ese tramo y el segundo auxiliar. Los dos auxiliares del lado intercambian sus lugares en cada paso. Si no hay tramo todavía en uno de los lados, dejamos $H$ en su extremo exterior y el otro auxiliar a continuación. Todos los demás bloques van en el medio. Esto incluye los centros de tramos retirados y todas sus adhesiones.

A la lista del tramo activo $V$ van todos sus bloques con centro presentes y, para la variante (2), algunos ordinarios. Los asignamos a una lista por vez, sin exceder el cupo $z_j(V)-q_j(V)$, hasta que el próximo bloque lo excedería o se alcanza la suma exacta. Por (2) queda disponibilidad para el otro lado y el déficit es a lo sumo uno. En esa lista la masa total de base $D_j(V)$, contando las adhesiones, satisface
$$
 z_j(V)-1\le D_j(V)\le z_j(V),\qquad
 |D_j(V)-D_{j-1}(V)|\le L+1.
$$
Las letras adheridas nunca cambian de bloque.

Para una lista de $m\ge1$ centros y mínimo de tramo $b$, sea $x$ la masa de su lista, sin auxiliares, dividida por $m$. Vale
$$
 b\le x\le b+\sigma+1.
$$
En un corte de masa $t$ de esa lista, con $k$ centros leídos, queremos
$$
 |t-kx|\le E,\qquad E=\sigma+2 .                                  \tag{3}
$$
Restamos $x$ a cada bloque con centro, sin alterar la masa de los ordinarios. Los valores centrados suman cero y pertenecen a
$$
 [-(x-b),\ \max(1,b+\sigma+1-x)] .
$$
La longitud de ese intervalo es a lo sumo $\sigma+2$. Para una lista de suma cero en $[-A,B]$ la regla de MC toma un positivo con acumulado menor que $A$ y un negativo en otro caso hasta agotar un signo. Los restantes conducen monótonamente a cero. Las sumas parciales quedan en $[0,A+B]$. Como la suma total es cero, al rotar la lista las sumas parciales se trasladan y conservan su oscilación. Ponemos así un bloque con centro inmediatamente después del auxiliar exterior. Se mantiene (3), pues entre las sumas trasladadas figura cero.

## 4. Ventanas de tramos que se mantienen

En un paso sea $W$ el peso de la letra incorporada. Los únicos bloques que pueden tener zonas prohibidas no vacías son los de centros de los tramos activos. En efecto, para los tramos retirados y los auxiliares se tiene peso de centro a lo sumo $W-1$, y los ordinarios miden a lo sumo uno. Las zonas son abiertas de longitud a lo sumo uno, como en MC.

Comparamos un tramo que se mantiene del mismo lado en dos filas. Sean $m,m'$ sus tamaños nuevo y viejo y $x,x'$ sus dos promedios. Se tiene $m=m'$ o $m=m'+1$. En el primer caso la masa de sus centros es idéntica y para $0\le k\le m-1$ vale $|k(x-x')|\le L+1$. En el segundo,
$$
 m(x-x')=W-x'+D_j(V)-D_{j-1}(V).
$$
Aquí $W$ es una letra del mismo tramo y $|W-x'|\le\sigma+1$. Así en ambos casos $|k(x-x')|\le \sigma+L+2$.

Sea $\delta=H-J$ para este lado. Para una mixta nueva con $k$ centros del tramo antes y un corte viejo con $l$ centros del tramo, sea $s-t$ la diferencia de sus posiciones físicas desde el borde usado, incluyendo el auxiliar exterior respectivo. Por (3), el cambio de promedio y la posible adhesión a los auxiliares,
$$
 |s-t-(\pm\delta+(k-l)x')|
 \le 1+2E+\sigma+L+2=C .                                         \tag{4}
$$
El signo es positivo cuando el nuevo auxiliar exterior es $H$.

- Con signo positivo, todos los cortes antiguos con $l=k$ están a lo sumo en $s$, pues $\delta\ge C+1$. Si $l=k+1$ están a partir de $s+1$, ya que $x'\ge b\ge H+1$ y $b-\delta-C\ge1$. Se aplica la misma comparación a las fronteras de la lista. Si $k=m'$ ya no hay $l=k+1$, pero el comienzo antiguo del auxiliar interior $H$ está a lo sumo en $s$ y dista de $s$ a lo sumo $\delta+C$. El auxiliar tiene masa al menos $H\ge\delta+C+1$. La zona de longitud uno termina dentro de ese bloque o en su extremo.
- Con signo negativo, todos los cortes con $l=k$ están a partir de $s+1$. Los de $l=k-1$, si los hay, están a lo sumo en $s$, por $x'-\delta-C\ge1$. Con $k=0$ los únicos cortes anteriores al comienzo de la lista vieja son el origen y la frontera del auxiliar exterior, ya considerada. No hay corte prohibido.

No se omiten otros cortes porque cada bloque tiene a lo sumo un centro y las fronteras son cortes. Cada examen vale sobre la palabra vieja completa. Las lecturas desde los dos lados son simultáneas por complementos.

## 5. Inicio y sustitución de un tramo

La entrada de MC se usa para el primer auxiliar del orden de pesos. En las palabras de los otros tres y del primer centro del primer tramo solo puede tener zona la letra inmediatamente anterior en el orden si trae grupo de base. En efecto, los pesos de los auxiliares difieren en al menos uno. Ponemos el bloque de esa letra en el extremo donde se había reservado su grupo en la palabra anterior. En el extremo opuesto reservamos el grupo de la recta con el centro siguiente, si existe. Son bloques distintos por la ausencia de tres centros en una recta. En la palabra del primer centro del primer tramo queremos los dos auxiliares $H$ en los dos bordes. El mayor de los cuatro pesos es uno de ellos y acaba de entrar. El otro puede ocupar el extremo opuesto porque no tiene zona. Designamos los dos lados para que los tramos impares empiecen por cualquiera de esos dos pares de auxiliares. No se necesita otra reserva ordinaria en esta palabra.

Al comenzar un tramo nuevo hay un solo centro de ese tramo en la palabra y su bloque se coloca inmediatamente después del nuevo auxiliar exterior. Si hasta ahora ese lado estaba sin tramo, tomamos como auxiliar exterior $J$, frente al $H$ del extremo viejo. Si había un tramo en ese lado, pasa al medio y los dos auxiliares intercambian sus lugares.

Con $H$ exterior antiguo, el bloque de centro nuevo empieza a distancia entre $J$ y $J+1$ del borde. Toda su zona cabe en el antiguo $H$. Con $J$ exterior antiguo había un bloque con centro inmediatamente después de él por §3. El inicio nuevo está entre $H$ y $H+1$, dentro de ese bloque antiguo, y su zona cabe ahí porque $H\ge J+1$ y el antiguo bloque de centro mide al menos $H+1$. Estos argumentos no usan comparación entre los promedios ni las cantidades de los tramos de reemplazo.

La condición de dos índices de distancia hace inofensivos los bloques de los centros del tramo retirado. El otro lado continúa por §4 si tiene tramo activo. No se usó ninguna cota para la cantidad de ordinarios o de centros retirados en la zona central. Las palabras siguen siendo las de los rayos reales y las ventanas, con la entrada, dan la serie y la pureza por el [Teorema 1 de la raíz](../../RESULTADO.md). $\square$

[Revisión independiente](REVISION_CUATRO_AUXILIARES.md).
