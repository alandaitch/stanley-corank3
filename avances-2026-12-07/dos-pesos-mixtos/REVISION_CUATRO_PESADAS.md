# Revisión independiente de las dos torres con marcas pesadas

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CUATRO_PESADAS](CUATRO_PESADAS.md). No usé una comprobación por enumeración.

## 1. El orden de las torres

En el núcleo quedan dos marcas en la recta $uv$, con $g\le K=o(n)$ ordinarios allí y $k=n-g\sim n$ exteriores. Todo tamaño ordinario interno al núcleo sigue acotado por $K=o(k)$. La cantidad de restantes es $O(k^2)$ por los pares ordinarios. Basta tomar las dos ramas por subsucesiones.

En [TORRES_DISPERSAS](TORRES_DISPERSAS.md) la salida por una segunda recta dominante exigiría un máximo que no sea $o(k)$. En efecto, la rama $K/\sqrt e\to\infty$ de esa nota da $n-K=o(K)$ para el máximo del núcleo. Queda el tablero con las listas de las torres en orden no creciente. En [MT_COMPARABLE](MT_COMPARABLE.md) todos los máximos son $o(k)$, incluido el de la cadena ordinaria. Así la condición de aplazamiento de §3 es imposible. Se usan las listas originales.

Las dos pruebas dejan elegir inicialmente los dos extremos. Ninguna de las dos torres desaparece. La primera no libera unidades hacia la izquierda. Si la última baja, es la última afectada y no agrega una unidad a su derecha. Si no baja, las demás partes conservan su orden respecto de ella. El borrado de unidades y las agrupaciones de unidades persistentes también dejan ambos extremos. La lista de una torre contiene $i-1,\ldots,0$ por cada grupo de tamaño $i$ fuera de $uv$. En el orden no creciente la posición $s$ tiene por tanto valor al menos $(i-s)^+$. Las cotas de proyección de (1) siguen de las partes extremas opuestas.

## 2. Criterio y paredes

En la pared de $p$, un corte $L$ en $z$ que cumpla (2) tiene altura $W-L\ge W-sw-\mu_s$ en $y$. Para $sw\le D$ se tiene
$$
 D-sw\le a+(i-s)w\le\mu_s .
$$
Al superar $D$, los saltos de tamaño a lo sumo $Kw$ bastan mientras se alcance $kw$ antes de la reserva. La reserva garantiza que el corte es propio. Si se comienza directamente por las clases ordinarias vale la misma prueba de los saltos. Esto da también la variante de $q$.

Sin ternas internas la pared de $p$ alcanza $a+(n-\delta-j)w$ antes de reservar las clases de $v$ y de $pq$. La hipótesis (4) es exactamente la suficiencia de esa masa. En la otra pared se llega al menos a $b+(n-K)w$ antes de dejar la clase de $u$ al final. La masa final en esta segunda pared es al menos $a\ge d$. La primera ya alcanza la igualdad cuando $d>0$. Con tres marcas pesadas, maximizar $g$ entre las tres da $j\le g$. Con $a\ge2Kw$ basta $\delta+j\le2K$.

Si $p,q,u$ son colineales, la clase final de $u$ en la pared de $q$ tiene masa exactamente $d$. En la de $p$ la menor clase marcada tiene masa a lo sumo $a+\delta w$, y la mayor está entre $d$ y $a+b$ porque $\delta w\le b$ y $jw\le a$. Alcanza la reserva para la arista y quedan al menos $nw$ antes de ella. El incremento inicial exigido corresponde a un grupo de $\delta$ ordinarios sobre la recta por $u$ al retirar $p,q$. La cota sigue valiendo para $\delta=0$.

Si $u,v,q$ son colineales, la lista de $p$ sigue teniendo dos clases marcadas distintas. En la pared de $q$ las clases puramente ordinarias suman $kw$ antes de la clase conjunta. Esta pesa al menos $d$. Si hay tres marcas pesadas no colineales, se puede elegir la exterior y una de la terna interna para volver al caso anterior. Si están las cuatro en una recta se aplica directamente [CENTROS_FIJOS](CENTROS_FIJOS.md).

En todas las ramas se verifican las dos inclusiones y la igualdad requerida en al menos una proyección de arista cuando $d>0$. Son las condiciones de dos paredes de [CUBO](../h-salto/CUBO.md). El ejemplo final con tres grupos disjuntos de $K$ ordinarios y $g=0$ es compatible con la unicidad de la recta por par y deja $\delta+j=2K$. Muestra el límite de (4). El resultado mantiene $K=o(n)$ y sus condiciones de pesos o incidencias. No produce un umbral efectivo.
