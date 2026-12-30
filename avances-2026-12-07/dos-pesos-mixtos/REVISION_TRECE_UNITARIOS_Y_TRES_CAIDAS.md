# Revisión de Tres caídas desde trece unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura y márgenes

Revisé [Tres caídas desde trece unitarios](TRECE_UNITARIOS_Y_TRES_CAIDAS.md) junto con [PS](PIEZAS_DE_SEIS_COLUMNAS.md), [FT](FRANJAS_PARA_TRES_CAIDAS.md) y [TC](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md). Escribí el [control independiente](revision_trece_unitarios_y_tres_caidas/prueba.cpp) antes de leer el programa del autor.

La mejora (2) cuenta las rectas con un doble interior y al menos un doble exterior. Cada una contiene un solo doble interior porque es distinta de la fijada. Al contar con multiplicidad por los dobles exteriores, el exceso $j-1$ no pasa del corte, también para $j=1,2$. Esto da la cota con $K-\delta$.

En la rama $F<D$, la menor cantidad de unitarios entre las tres rectas elegidas no supera $\lfloor(u+3)/3\rfloor$ por las intersecciones de a dos. El paso $u=13$ permite cinco. La cota resultante para $B\le W/2$ da $4F\ge8W-4B=4D$. Para $B>K$ y $v\ge4$ el exceso sobre $4D$ en la cota de la nota se escribe como
$$
   (v-4)(B-K)+(u-13)K.
$$
Para dos o tres exteriores unitarios se usa $i\ge10$. Cuando queda uno, la desigualdad estricta $l>(i-9)K/4+4$ y el otro conteo de parejas dan (3). La cota $4F\ge2W+9K+30$ usa $i\ge12$. Con $F_0\le2$ deja un margen de al menos $5K-10$ en $4F'\ge2L+6a+24$. El margen $q'-C'\ge0$ al descontar las piezas de lado ocho se mantiene para $j=0$. Para $j>0$ sirven las dos comparaciones de FT, §2, pues $F'\ge2a+8$. Las alturas de las piezas son pares y la cota de $B$ permite perder trece filas por franja de ocho columnas.

En (4) verifiqué 23 406 pares con márgenes mínimos de 78 en el consumo y seis en las alturas. Para $K\ge104$, al sustituir $f_m\ge k+11-K$ en la rama de $5k/9$ de la cota de $8p-\lfloor k/3\rfloor$, el numerador antes del techo en $J_0$ no supera $2K+2$. Con $f_m\ge10$ en la otra rama, el mismo límite vale por $K\ge104$. Así basta $K/4+2$. Verifiqué los dos polinomios restantes y sus derivadas en el extremo izquierdo.

## 2. Ensayos y filtros

Con $F\ge D$, TC, §4, y FT, §4, se aplican también para $13\le u\le15$. Para $K=6,7$ en el segundo argumento la condición $v\ge5$ se sigue de $d\ge6$ y $v=2d-K$. En la parte finita $K\le8$ da $B\ge6$, y para $K\ge9$ la cuarta columna tiene al menos seis celdas por el triángulo de lado $K$. Esto conserva el arranque de las franjas de FT.

Comprobé en las diez piezas la ecuación de edades, la protección de ambos bordes, los histogramas y los límites de $C,M,F$. Una pila cuesta a lo sumo $7k/3$ en $C$ y gana al menos $k/4$ frente a los cuadrados ocupados. Por tanto, tras verificar explícitamente $C_0\le c$ y $r_0\le\lceil k/4\rceil$, se puede ampliar el ideal como en PS y completar con TC, (5). Minimizando primero $F_0$ y después $C_0$ se obtiene un criterio suficiente.

Para $\sigma$ comprobé las rectas con unitarios de masa al menos cinco. Si $J=0$ usan al menos diez parejas de unitarios. Para $J=1$ tienen $I\ge3$. Para $J\ge2$ ya se tiene $5IJ\ge10$. Las de esa masa sin unitarios tienen corte positivo. En el primer término para $P(n)$ el presupuesto de parejas es $A'$. En los tres siguientes, las parejas de rectas concurrentes en un unitario se cuentan a lo sumo una vez. Se pueden agregar las dos rectas etiquetadas porque $t>0$ y son distintas, incluso si $B=t$. La suma ponderada de las incidencias está acotada por $(t-z_1)P(n)+z_1P(n+1)$ al desplazar longitud hacia las primeras posiciones. Sin segundo corte hay $e=0$.

En la primera disposición de $W$ impar, para $\delta\le e_0$ se usa directamente $e_0-3\delta\le\lfloor k/2\rfloor-2\delta$. Si $\delta>e_0$ se tiene $U+\delta\le W$, que basta cuando $\beta=1$, y $U+\delta\le W-B$ cuando $B$ es impar. En la tercera disposición se conserva fuera de las primeras $t$ posiciones el límite de alturas por el segundo corte máximo. Las dos partes fijas dejan exactamente $e+\delta$ posiciones.

## 3. Cálculo independiente y segunda lectura

El [registro](revision_trece_unitarios_y_tres_caidas/prueba.log) se reproduce desde su carpeta con aserciones activas.

~~~sh
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~

Recorrí $k$ en sentido decreciente. En el primer desglose fijé $u$ e $i$, obteniendo $b,l,z$ por paridad y masa. En el segundo hice crecer $e$ y calculé $\delta$ por diferencia. Para las cuatro cotas de incidencias usé una tabla de mínimos de
$$
              \left\lfloor b/q+n(q+1)/2\right\rfloor .
$$
Se puede recorrer hasta $q=106$ en todas las consultas. Si $b\le Q(h)$ y $n\ge1$, el argumento del piso no decrece desde $q=h$ por la diferencia $n/2-b/(q(q+1))$. Aquí $h$ puede tomarse igual al máximo entre $u$ y el número de rectas consultadas más dos. Para el último nivel recorrí las partes de menor a mayor en cada llamada, respetando una lista no creciente y un mínimo de parte dado por la masa y el número de plazas disponibles.

La recurrencia de las pilas usa pares de enteros y tablas completas de alturas. Se conserva un resultado por lista de alturas pares disponibles desde cuatro. Las pilas de más de 400 treses se omiten y el límite de altura en medias filas es válido por $3n\le4k$ en cada pieza de altura $n$. Las 1 230 listas consultadas dieron 321 696 cierres por esta vía. En ninguno hizo falta consumir más de $2k$ en $C$.

| Nivel | Casos | Casos por órdenes adicionales |
|---|---:|---:|
| 0 | 137 687 855 | 0 |
| 1 | 369 714 | 34 065 |
| 2 | 48 726 409 | 85 138 y 2 355 |
| 3 | 314 | 4 304 particiones admisibles |

Se excluyeron seis ternas sin corte por la desigualdad de área de PS. No quedó ninguna partición pendiente. Los cinco números de cierres coinciden con los del autor. En segunda lectura verifiqué los redondeos de $r_0$, el caso $C<19p$, el consumo de pilas, los filtros por parejas y área y la prueba de los órdenes reales del último nivel. Reproduje ambos registros. No encontré brechas.
