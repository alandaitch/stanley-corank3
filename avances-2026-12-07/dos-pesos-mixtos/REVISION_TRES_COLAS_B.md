# Revisión de tres colas, presupuestos y paridades

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisión independiente de [Tres colas](TRES_COLAS.md), con alcance en los §§6–9 y las definiciones usadas allí.
En este alcance no quedan objeciones.
Los recorridos finitos de las desigualdades (14) y (16) son parte de la prueba candidata.
Los ensayos numéricos sobre la paridad y las ventanas son datos auxiliares.

## 1. Presupuesto de recuperación

La cota básica de $E$ resulta de (1) y $K\ge J+2$.
Si $s+z+u\ge3J-1$, entonces $z=t$ y $\max(s,t)=J$ por $a\le J-2$.
Las dos rectas disjuntas del haz de $p$ tienen al menos $J+2$ y $t+2$ exteriores.
Los pares cruzados determinan rectas distintas, que junto con las dos rectas iniciales dan el producto de sus tamaños más uno aun después de descontar la final.
Esto justifica las tres filas de la tabla de §6, incluida la de $g=1$.
También $L\le J-l$ y $H\le3J-a-2l-g$.

Para $J\ge256$ se tiene
$$
      \frac{W+T+(7H+5L)/6}{E}
        \le\frac9{10}+\frac2{J^2}+\frac1{\sqrt J}+\frac{13}{3J}<1 .
$$
Para $J<256$ basta el $E$ mínimo de cada fila, pues los incrementos de $\lfloor\sqrt{aE-1}\rfloor$ son a lo sumo uno en el intervalo.
En el [control independiente](revision_tres_colas_b/control.py) tomé $U=3J-a-g$.
El entero que debe acotarse por $6F+5$ es
$$
       6(W+T)+7(U-2l)+5(J-l)
         =-9l^2+(6U-22)l+6T+7U+5J .
$$
Tomar el entero más cercano a $(6U-22)/18$ recortado a $[1,a]$ basta para cada triple $(J,a,g)$.
Se comprobaron 96.375 máximos cubriendo las 8.193.375 posibilidades de (14).
En (14) el margen mínimo después del redondeo es uno, con $(J,g,a,l)=(8,2,4,4)$.

## 2. Presupuesto para las diferencias

Al expandir la cota de $C$ más $W$ aparecen los términos de (15).
Usar $r\ge l\ge2$ da la segunda desigualdad de (15).
Para (12) se necesita que $C+T+W-E$ no exceda el doble de su lado derecho.
Como ese lado es entero, esto basta incluso con el techo en $\delta$.
El $12$ de (16) cubre $2+2\cdot5$ y la parte radical se cubre por
$1+2\sqrt{2/3}<8/3$.

En la cuenta de cuatro rectas, por los tamaños de los grupos se tienen
$$
       K(s+t+u)+(s+1)(t+u-1)+t(u-1)
$$
pares.
La recta final no contiene parejas cruzadas.
Las otras tres escogidas pueden contener parejas por encima de su presupuesto.
Sus excesos respectivos son a lo sumo $(s+1)-6$, $(2t+1)-1$, $3u-6$.
Los otros rayos de $P$ pueden exceder uno solo si tocan los tres grupos fuera del escogido en $P$.
Se requieren entonces puntos distintos de la final y el exceso adicional no supera $2K$.
Al restar se obtiene la cota que da $F_4$ usando $K\ge J+2$.

Con tres rectas, de $K(s+1+u)+(s+1)u$ pares se descuentan hasta $(s+1)-3$ y $(2u+1)-3$ por las otras dos escogidas y hasta $2K$ por los demás rayos de $P$.
De ahí resulta $F_3$.
Los presupuestos de las rectas sin escoger son correctos porque cada recta distinta encuentra cada grupo a lo sumo una vez.

En las comparaciones con los dos promedios el término lineal en $E$ crece con pendiente al menos $2/5$, mientras que la raíz ponderada tiene derivada a lo sumo $4\sqrt{a/E_0}/3\le2/5$.
Para $6\le J<256$ se pueden evaluar los extremos por separado antes de elevar al cuadrado.
Reconstruí ambas cuentas de pares y comprobé 380.988 esquinas sin repeticiones.
Si $X$ es cinco veces el promedio menos $5(G+12)$, se verificaron $3X\ge0$ y $(3X)^2\ge1600aE_0$.
El mínimo margen cuadrático global fue 29.225.

Para $J\ge256$, la estimación en tres rectas usa $a(s-a)\le s^2/4$ y $J\ge s,u$.
En cuatro rectas, tras $J(s+t+u)\ge\sigma$, el coeficiente de $s$ en la cota inferior es $2-J/5<0$.
Se puede usar $s=J$ y minimizar separadamente los términos lineales en $t,u$ aun en $[0,J]$.
Se obtiene $2J\min(a,J/5)+2(J-a)-9$, que domina el término radical en las dos ramas indicadas.
Así (16) cubre ambos rangos.

## 3. Paridad y ventanas

Con una pérdida especial de $\lambda$ puede elegirse como pivote una unidad del segundo tramo cuando ambas cantidades son impares.
Con una de $\mu$ se puede emitir la unidad de $\nu$ si esta también pierde o bien desplazar $\nu$ intacta una posición a la izquierda usando la unidad inmediatamente anterior.
La existencia de esa unidad resulta del primer tramo positivo.
Los nuevos cortes de la parte desplazada tienen sus apoyos una unidad a la derecha.
El antiguo extremo derecho persiste como corte después de la unidad trasladada.
Si $\nu$ ya no está activa se puede redistribuir la marca entre tramos contiguos.

Retirar los pasos con única pérdida especial de $\nu$ cuesta hasta dos unidades de pérdida por paso al reinsertarlos.
En los restantes, desde un estado malo seguido de una baja, se puede anticipar la próxima subida de una unidad a total par, eligiendo la corrida impar que recibirá esa subida.
Los pasos de aumento doble en estados de total impar solo intercambian esa elección.
Una vuelta a total par mediante una baja termina bien en cualquier caso.
Por ello las transiciones de malo a malo exigen aumento neto de al menos dos y un paso intermedio.
Las transiciones descendentes entre totales pares terminan bien y bajan exactamente dos.
Esto da $d\le U\le g$.
Hay hasta $g-d$ transiciones directas, y
$$
           2(g+b')-(g-d)-6(b'-g)=3(g-d)+4r'\ge0 .
$$
Se obtiene (17) tras añadir bajas finales para cerrar y reinsertar las permanencias omitidas.
La capacidad de parejas resultante es entera, así que alcanza para el techo de la rebaja por (11).
Eliminar cortes de parejas disjuntas conserva un testigo para cada corte siguiente porque nunca se eliminan dos cortes consecutivos.

El programa recorrió las ocho posibilidades de pérdidas especiales en cada paso hasta longitud diez.
Para cada secuencia conserva el mínimo de seis veces la pérdida menos $7H+5L$ por estado $(A,B)$.
Cuando dos vectores difieren solo en una constante, basta retener el de mayor coste base porque las transiciones posteriores son las mismas.
A diez pasos quedaron 15.533 vectores.
También se ensayaron 863 transiciones de composiciones con barras de largo cuatro y dos tramos de hasta tres unidades, incluidos 16 deslizamientos.
Se comprobaron los extremos, la cantidad de marcas alcanzable y los apoyos, incluso considerando la eventual eliminación de cortes de parejas disjuntas.

## 4. Segunda vuelta

El [registro independiente](revision_tres_colas_b/control.log) se obtuvo antes de consultar los programas del autor.
Después revisé el programa de desigualdades y el de cadenas, las precisiones del §8 y el §9.
El primero comprueba el signo antes del cuadrado y usa los rangos indicados.
En (16) incluye las repeticiones de los intervalos degenerados, de ahí las 382.500 pruebas frente a mis 380.988 esquinas.
El programa de cadenas incluye el caso de desplazamiento aislado y ensayos de los datos numéricos.
Reproduje ambos registros del autor y el mío sin diferencias.
