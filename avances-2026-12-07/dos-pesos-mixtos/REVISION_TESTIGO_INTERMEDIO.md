# Revisión del criterio con testigo intermedio

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé a mano [Testigo intermedio](TESTIGO_INTERMEDIO.md) y cotejé sus pasos con [Separación por terna](SEPARACION_POR_TERNA.md), [Umbral absoluto](UMBRAL_ABSOLUTO.md) y las precisiones de salida de [CA](SALIDA_MAXIMA_CA.md) y [NF](SALIDA_MAXIMA_NF.md). Intervine en la redacción de la nota auxiliar de salida de CA. No usé código ni dictámenes sobre el nuevo criterio.

## Primera ronda. Puntos ajenos a una recta

En el segundo caso de la disyunción, el testigo puede estar en cualquier lugar, incluso ser el punto intermedio de la terna si su peso lo permite. En todo caso $b\le z/L<z$ excluye a cualquier máximo global. Con $f$ máximo elegido y $W$ máximo sin $f$ se obtiene $Lx\le b\le W$. En el primer caso se tiene $Lx\le y\le W$ aunque haya empate entre los dos mayores. Ambas ramas dan $Lx\le z$.

En cualquier sublista ordenada de una recta, $w_{i+2}\le w_i/L$ se deduce de la terna de posiciones consecutivas en esa sublista. Para las posiciones $3,5,\ldots$ se empieza con $w_3\le W/L$ y para las pares desde la cuarta con $w_4\le w_3$. La suma de las dos series es a lo sumo $2W/(L-1)\le W/(10C)$. La comparación con $W$ usa el sistema actual completo. No depende de que el testigo figure en la sublista. Si todos los términos miden a lo sumo $A>0$, empezar las dos series en las posiciones primera y segunda da $2A/(1-1/L)<3A$. Las listas de cero, uno o dos elementos también cumplen las cotas.

## Segunda ronda. Pérdida de testigos

La disyunción con testigo externo podría romperse al quitar puntos. Verifiqué cada uso inductivo. El último punto $f$ se retira en ambos casos y por tanto el mayor peso $z$ de toda terna sobreviviente es a lo sumo $W$. Para una de ellas que dependa de un testigo, todo testigo original satisface $b\le W/L$. Como $C\ge1/a_i$ y $L=100C$, se tiene $b\le a_iW/100<a_iW$ y también $b<W/2$. En los dos llamados se conservan **todos** esos puntos. Esto incluye ternas que contengan al superior elegido en la primera rama o al centro adelantado en la segunda. En cada iteración posterior se vuelve a aplicar la comparación con el máximo sin el último de esa iteración.

Las operaciones de CA y de Umbral absoluto sobre bases ampliadas no usan una nueva hipótesis inductiva de Testigo intermedio para ellas. No hace falta preservar allí puntos que solo servían de testigos. En rango menor que tres, el vacío y una única clase en la palabra de un punto final con anteriores dan la salida inductiva.

## Tercera ronda. Intervalo vacío

El intervalo es cerrado y se separan todos los pesos en menores que $a_iW$ y mayores que $d_iW$. Los superiores incluyen al menos a $f$ y un punto del resto de peso $W$. Como $\delta\le a_i/10<d_i$, una recta con tres superiores violaría la cota del tercer peso. Si no hay inferiores, basta el orden no decreciente con $f$ último y un bloque máximo en el borde.

Si hay inferiores, aplicando la estimación de la sublista solo a los inferiores de cada grupo se obtiene $K<3a_iW$. De ahí $C_{1/d_i}K<3d_iW/10$, con los superiores no libres entre $d_iW$ y $W$. Para cualquiera de los primeros superiores que elija la rama de salida se usa una restricción propia con él al final. El grupo por ese punto y el segundo, incluso si el segundo es $f$, está entero en la lista inicial sobre los inferiores. Un extremo de masa máxima alcanza la reserva de la entrada débil, sin necesidad de que sea el mismo grupo. Se conserva el ideal anterior a la primera inserción superior y se usa una sola vez esa inserción. La salida de CA da el extremo máximo de la palabra final pedida.

## Cuarta ronda. Cuatro intervalos ocupados

En unidades de $\delta W$, la masa individual máxima sin $f$ es $M=10C$. El umbral cuatro excluye tres centros colineales. En una recta por dos centros la suma de los restantes es a lo sumo uno, y los grupos de base en cualquier recta miden menos de doce. La cota de doce se aplica también a grupos ordinarios antes de insertar todos los centros. Ningún ordinario puede llegar al máximo de la lista de $f$, que es al menos $M$. Por tanto un bloque máximo lleva una sola letra de centro $g$, con peso al menos $M-1$. Los cuatro puntos seleccionados en los intervalos están estrictamente entre cuatro y $M/2$ y son distintos de $g$.

La inducción sobre los pesos menores que $M/2$ junto con $g$ expone un extremo máximo. Cubre el aporte de la recta por $g$ y el centro siguiente, ya presente como grupo en la palabra de $g$. Al agregar $g$ los demás bloques pesan a lo sumo $\max(M/2+1,12)\le M-1$. Ello permite el primer orden requerido por las guardias. En los pasos posteriores la zona de $g$ desde su propio extremo mide a lo sumo $w(g)+1-M/2\le w(g)$. Si la primera palabra con $g$ como letra ya es la de $f$, tampoco hace falta otro paso.

## Quinta ronda. Relleno y ventanas

En P un paquete sigue teniendo tres letras de centro y tres aportes de a lo sumo uno. Cada bloque separado del paquete pesa menos de $M/3+1$ y los dos extremos del paquete miden al menos $\kappa M$. En M la compensación de los $r$ aportes a medianos sigue disponible porque $S\ge4t\ge r$. Los bloques de relleno libre miden menos de doce o a lo sumo $\kappa M+1$, que supera doce. En ambos casos las adhesiones a los exteriores siguen costando a lo sumo una unidad cada una. La masa de base puede ser nula.

Así la única modificación de la cota de error para el inicio de una zona interior es el cambio de $q=5$ a $q=12$ en P. Más directamente, en Umbral absoluto se prueba $2E+12l+3h+42\le\varepsilon M/10$. Al usar $q=12$ en $2E+12l+2q+3h+40$ se suman veintidós sobre aquel límite y se queda por debajo de $\varepsilon M/4$ dado que $\varepsilon M\ge10^5l$. Frente a $\varepsilon M\le\gamma\le\kappa M/100$ hay margen para una zona de longitud uno en el primer bloque real de masa al menos $\kappa M$ tras el corte comparado. En M queda intacta la comparación con $\Gamma$ y $a_2M$. En la palabra de $f$ sigue expuesto el bloque de $g$ elegido por su masa completa. La aplicación del Teorema 1 conserva los pesos originales.

## Sexta ronda. Corolario

Entiendo la cota $H$ para **cada par** de valores sucesivos distintos. En una terna con $HL^2 x\le z$, el primer peso del sistema que alcanza $Lx$ tiene predecesor porque $x<Lx$, y pesa menos que $HLx\le z/L$. El testigo obtenido está en el matroide. La familia de ternas con pesos $(1,1,L^2)$ y un único punto adicional de peso $L$ puede elegirse con ternas disjuntas. Su testigo común no pertenece a ninguna de ellas.

**Dictamen favorable.** No encontré objeciones de fondo. La conservación de los testigos es específica de las dos restricciones usadas en esta inducción.
