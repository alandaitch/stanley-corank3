# Revisión del cuarto inserto sin tres unitarios colineales

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Resultado

Revisé [Cuatro unitarios insertos](CUATRO_UNITARIOS_INSERTOS.md) frente a [Conos en tres caras](CONOS_EN_TRES_CARAS.md), abreviado CC. La primera lectura usaba $n\ge120$. Durante la revisión propuse las mejoras de los §§4 y 5 que permiten $n\ge32$. La segunda lectura y la verificación de los programas se hicieron sobre este último enunciado. No encontré brechas. La prueba del reparto y el pegado es a mano.

## 2. Proyección y polinomio

El corte $u$ de una escalera de masa $M$ da una esquina $(u-1,M-u-1)$. Desplazar ambos exponentes una unidad cambia el corte a $u+1$ y el total a $M+2$. En la cara 3 esto da las partes de los extremos aumentadas en uno. Si falta el grupo extremo, el intervalo de la arista del cubo exige el corte de distancia uno de ese extremo. Se obtiene en ambos casos (4) del texto. Para agregar el cuarto unitario, cada corte sigue siendo un corte o pasa al entero siguiente. Esto incluye la inserción de una parte uno si $c=0$.

En el numerador por $(1-y)^2$, para una pareja entre las primeras tres caras el cambio por tamaño $k$ respecto de cero es
$$
          2y^3D_k+y^2(1-y)D_k=(y^3+y^2)D_k.
$$
Es lo mismo que para una pareja con el cuarto unitario. La igualdad permite permutar los seis tamaños. Las privadas se pueden redistribuir porque todas contribuyen $y^3D_k$. La lista de longitudes del núcleo simple no se altera.

## 3. Capacidades y paridades

Para $s<3$, las dos capacidades junto a $t_6$ son no negativas por el emparejamiento de extremos. La tercera es al menos $(n-12+3s)/4$ pues $g-t_1-t_2\le4$. Para $3\le s\le8$, la primera capacidad alcanza $(n-6+s)/2$, que es al menos $2s$. Para $s\ge9$ la segunda y la tercera partes largas miden a lo sumo $(s+3)/2\le s-3$. Al intentar colocar cualquier parte posterior de tamaño $k$, un fallo daría
$$
             H+\delta\ge 3n-2X-3(k-1)+k+4(k-3)
                         \ge 2s+n-21+2k>2s .
$$
La paridad del total de unos se conserva al romper doses. La regla de romperlos primero en la cuarta fila mantiene el refinamiento.

Cuando escasean los unos, de $X\le2g+5/2-H/3$ y $H\le25$ salen $H+X\le31$ y $T+X\le19$. En particular las dos capacidades iniciales superan $H$ y $f_4-T-3\ge10$. La paridad de una capacidad es la del grado de su vértice en el grafo de tamaños malos. El mínimo de vértices de grado impar para $m=0,\dots,6$ aristas es respectivamente $0,2,2,0,0,2,4$. Revisé las elecciones de las parejas de bloques para cada $m$, incluida la pareja mixta para $m=2,T=1$. Cuando se precisan dos treses, con $m=2$ el presupuesto sobre las impares es a lo sumo ocho y con $m=6$ a lo sumo trece. Una impar mayor que tres ya consume al menos nueve. Las cotas de $q$ obligan a que existan los dos treses. Su colocación en la tercera y cuarta filas conserva el refinamiento.

## 4. Uso de CC

El presupuesto en las tres caras baja en una unidad por cada ocurrencia contada en (5). El supuesto global $\sum_v t'_v\le n$ de la geometría original de CC no hace falta en las cuentas a mano de sus §§3–7. Se requieren las capacidades individuales, las cotas de costes y la cota de las sumas de dos longitudes grandes. El texto final explicita esta distinción.

Con tres caras activas y presupuesto $2n$, la pérdida de una unidad en la cota de $2L$ no cambia $L\ge Y_2$. La igualdad de coste en la obstrucción de pureza de dos privadas y una libre no deja presupuesto para la privada larga de la otra cara activa. Con dos activas y un vértice grande $t'_1\ge3$, en la rama con libres se ahorra al menos una unidad en el margen de la cara 3. Si $L<\min(Y_1,Y_2)$, necesariamente $Y_1=Y_2=L+1$ y la cota de la cara 1 da al menos $-1+R'-1+(t'_1-1)_+\ge0$. Las reservas de separación estricta del §7 de CC se mantienen.

Para $t_6=2$ los traslados del §6 de CC solo cambian una cara activa. La 3 es inactiva en la rama correspondiente. Para $t_6\le1$ las dos caras que reciben privadas largas pueden desplazar bloques unitarios conservando los mismos extremos en las otras caras incidentes. La cota por intersección da separación estricta de un cono en un vértice frente al lado opuesto. Si faltan dos lugares para conos de ancho uno, los dos puntos adicionales de la construcción se separan de la arista por al menos dos unidades. Por tanto el control de la cara 3 necesario en (4) se conserva en toda la prueba.

## 5. Controles

Escribí el [control independiente](revision_cuatro_unitarios_insertos/prueba.py) antes de consultar el programa del autor. Tras el cambio de umbral adapté los límites numéricos del control. Su [registro](revision_cuatro_unitarios_insertos/prueba.log) incluye pruebas de capacidades, márgenes de dos caras activas, escasez de unos y paridades. Además se construyen $144$ ejemplos pequeños con tamaños compartidos cero o uno, usando un doble distinto por cada grupo compartido no vacío. Se verifica la proyección, el pegado y los $3312$ coeficientes del ideal de divisores de los maximales.

En la segunda lectura repetí los dos controles con Python 3.12.16 y aserciones activas. Se reprodujeron los dos registros. Los ejemplos no intervienen en la demostración.
