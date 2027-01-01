# Revisión de las omisiones de ocho exteriores y del recorte de una caja

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** Revisé [OMISIONES_OCHO](OMISIONES_OCHO.md) y [UNA_CAJA](UNA_CAJA.md) por lectura y cuentas propias. Las dos pruebas pasan. En la primera hay que entender que la recta tiene exactamente los tres centros indicados y que las omisiones son suficientes. En la segunda, la imposibilidad es para el recorte indicado con tres brazos de composición constante. No excluye otros pegados.

## 1. Intervalos y fronteras

Tomé $y$ como coordenada del corte. Una proyección rectangular con tamaños $Y,Z$ incluye su esquina $(Y-1,Z-1)$. La regla de [D′, §6.2](../../continuacion-2026-11-27/informe.md) pide el intervalo cerrado $[Y,8w+B+C-Z]$. Para los brazos obtenemos respectivamente $[B,3w+B]$ y $[B+6w,8w+B]$. Contienen $3w$ y $B+C+6w$. La caja central proyecta dentro de esos rectángulos.

En la pieza de $Q$, el bloque de $(0,i,j)$ pide $Y=B+(i+1)w$ y $Z=C+(j+1)w$. Restando $B$ y dividiendo por $w$ queda $[i+1,7-j]$. Los cuatro cortes normalizados caen en
$$
 [2,3),\quad [4,5),\quad (5,6],\quad (6,7].
$$
En grado cinco los intervalos son $[i+1,i+2]$. Para $i=1,3,4,5$ sirven los cortes uno, dos, tres y cuatro en ese orden. Para $i=0,2$ también hay cobertura si $B=w$. En grado cuatro los intervalos son $[i+1,i+3]$. Para $i=0,1,2,3,4$ sirven los cortes uno, uno, dos, dos y tres respectivamente. Todo intervalo de grado menor contiene uno de grado cuatro. Al tomar $B=C=3w/2$ con $w$ par, los cuatro cortes normalizados quedan fuera de $[4,6]$. Eso confirma el límite de la misma disposición.

Los dos treses consecutivos del brazo de $B$ exigen las columnas cero y tres en la cara $y=0$. El otro brazo no tiene treses. Al unir estas omisiones con las de la proyección sobre $x=0$ se obtienen exactamente los tres puntos anunciados para la construcción uniforme.

## 2. Ideal unitario de la restricción

Las seis rectas de dos puntos y las tres ternas son distintas porque ninguna secante de $Q$ corta la recta de los centros en dos puntos. La partición en cuatro pares impone el máximo cuatro. Una recta de cuatro debe usar los dos puntos sueltos de la partición con dos ternas. Por unicidad de la recta por ese par hay a lo sumo una. Por tanto $3L_3+6L_4\le28-6$.

Cuando $L_4=1$, quitar $(0,0,4)$ y sus tres sucesores descuenta una unidad de grado cuatro y tres del grado cinco. De los seis candidatos de grado cinco con $x=0$ ya se han quitado dos. Restan cuatro. El punto adicional $(3,0,2)$ es distinto de todos estos. Hay lugar para las restantes $L_3-1$ bajas, incluida $(0,2,3)$. Sin recta de cuatro hay lugar para ambas omisiones requeridas con $x=0$. Una tercera en esa cara pide $L_3\ge4$ si no hay recta de cuatro.

Toda baja de grado cinco con $x>0$ tiene $y=0$. Por eso cada punto restante de grado cuatro con $x>0$ conserva el sucesor en $y$. Desde $x=0$ el único sucesor en $x$ en riesgo sale del propio punto borrado de grado cuatro. En grado tres no se pierde ningún sucesor en $x$. Los déficits concuerdan con [BANDAS, §1](BANDAS.md). Así la construcción es pura y el pegado exterior usa (15) de D′ con los ejes permutados.

## 3. Una sola caja recortada

En la caja de $A,B$ la única esquina de grado total máximo es la superior. Si se elimina, la pureza obliga a prolongar cada punto conservado fuera de esa caja. Un camino creciente sale por el brazo de $A$ o por el de $B$, pues la tercera coordenada ya está por encima del cubo. El cierre por divisores de esos brazos obliga a mantener sus proyecciones completas. En cada brazo el tramo de la coordenada pequeña es un producto. De ahí que la altura exigida sea constante en toda la caja, e igual al máximo de las dos alturas proyectadas.

Para la escalera de pesos $A,B,C$, la suma por franjas es
$$
 H_J=[A][B]+u^B[A][C]+u^A[B][C].
$$
Al restar $[W]H_J$ de la caja central y las tres cajas de pares, queda $[A][B][C](1-(1-u)[W])=u^W[A][B][C]$. El recorte de espesor $r$ quita exactamente $u^{W+C-r}[A][B][r]$.

Con $t=u^{-1}$, al multiplicar la igualdad de series por $(1-u)^3/u^{W+A+B+C}$ obtuve
$$
 (t^A-1)(t^B-1)(t^C-t^r)+
 \sum_i(t^{a_i}-1)(f(P_i)-f(Q_i))=0.
$$
La división se hace antes de reducir módulo $t^w-1$. Se obtiene el signo de UNA_CAJA. La reducción elimina todas las partes originales.

## 4. Momento cíclico

El desplazamiento de $I_a$ por $x\in\{0,\ldots,w-1\}$ hace volver al principio a $\max(0,x+a-w)$ términos. El momento de la diferencia es $g_a(x)$, la distancia dirigida de la nota. El mínimo usa un solo sentido, pues dos pasos opuestos cuestan $w$. Tampoco da una vuelta completa innecesaria. Esto prueba la subaditividad y permite interpretar sus igualdades como concatenaciones de caminos mínimos.

Si $r\equiv0$, el momento derecho es a lo sumo cero y cada término izquierdo es no negativo. Todos los residuos nuevos son nulos. En una raíz primitiva de orden $w$ los factores $I_A$, $1-t^B$ y $1-t^C$ son no nulos. Esto excluye también la opción sin recorte.

En el caso restante, el brazo que aporta el extremo $r$ tiene momento al menos $g_A(r)+g_A(-r)$. Es la cota superior del lado derecho. Por tanto se dan simultáneamente
$$
 g_A(C+B)=g_A(C)+g_A(B),\qquad
 g_A(B)=g_A(B+r)+g_A(-r).
$$
Los otros dos brazos solo tienen residuos cero. La primera igualdad obliga a $A+B+C\le w$ o $A+B+C\ge2w$. No queda una tercera posibilidad por empates. Si los dos caminos mínimos elegidos fueran de sentidos opuestos, se podrían cancelar dos pasos en su concatenación.

Al invertir $t$, se tiene $I_a(t^{-1})=t(I_w-I_{w-a})$ en el anillo cíclico. Los factores $I_w$ se anulan al multiplicar diferencias. El factor común restante es $-t$. La identidad transformada tiene pesos $w-a$, residuos opuestos y conserva suma de residuos cero en cada brazo. Además $g_{w-a}(-x)=g_a(x)$, por lo que se conservan las igualdades. Basta así el caso $A+B+C\le w$.

Ahora $B<w-A$. El único camino mínimo a $B$ es hacia adelante. Por la segunda igualdad, el representante de $-r$ cae entre uno y $B$. Las demás partes de ese mismo brazo deben realizar un camino mínimo a $-r$. Sus residuos suman ese representante como enteros, sin vueltas. Al menos uno es positivo. Ninguno alcanza $w-A$. Al restar el aporte de $r$, cada desplazamiento positivo restante pierde el índice cero sin recuperarlo. El coeficiente izquierdo de índice cero es estrictamente negativo.

A la derecha queda $I_A(1-t^{r+B}-t^C+t^{C+B})$. El intervalo que parte de $C$ no vuelve a cero porque $A+C<w$. El que parte de $r+B$ resta a lo sumo uno en cero, compensado por el término inicial. El coeficiente es no negativo. Esto verifica la contradicción sin depender de los pesos relativos entre los tres centros.
