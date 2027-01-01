# Dos marcas grandes y dos paredes con grupos ordinarios largos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

En un matroide simple de rango tres hay cuatro marcas de pesos enteros positivos y $n$ ordinarios de peso entero positivo común $w$. Sea $K$ el máximo número de ordinarios sobre una recta. No se limita la cantidad de secantes ni de ordinarios en cada una salvo por $K$.

**Teorema.** En una sucesión con $n\to\infty$ y $K=o(n)$, el vector $h$ del dual de la expansión es una O-sucesión pura desde cierto índice bajo cualquiera de las condiciones siguientes.

1. Una marca pesa al menos $2Kw$ y otra al menos $Kw$.
2. Tres marcas no colineales pesan al menos $Kw$.
3. Dos marcas pesan al menos $Kw$ y hay una terna de marcas colineales que contiene a una sola de esas dos.

En §4 se da una condición más precisa por incidencias. La prueba es a mano. Generaliza el procedimiento de [CUATRO_TERNAS](CUATRO_TERNAS.md) a grupos ordinarios sin cota constante.

## 2. Colocar las dos torres en los extremos

Si las cuatro marcas están en una recta basta [CENTROS_FIJOS](CENTROS_FIJOS.md). Elegiremos dos de pesos $a,b\ge Kw$ como $u,v$, respectivamente. Llamamos $p,q$ a las otras. Sea $Q$ el núcleo obtenido al retirar $p,q$, de masa $W=nw+a+b$. Hay $g$ ordinarios en $uv$ y $k=n-g\sim n$ fuera de esa recta.

**Lema.** En $Q$ se puede usar la pila de $k$ pisos del método MT, con la torre de $u$ primera y la de $v$ última en todos los pisos. Cada piso $s=1,\ldots,k$ tiene espesor $w$ en $z$ y masa $W-sw$. La primera y la última parte tienen anchos
$$
 \mu_s=a+j_s(u)w,\qquad \nu_s=b+j_s(v)w.
$$
Los incrementos de cada torre están en orden no creciente. Si un grupo de $i$ ordinarios está en una recta por $u$ distinta de $uv$, entonces $j_s(u)\ge(i-s)^+$. Lo mismo vale para $v$.

*Prueba.* Aplicamos las construcciones de CENTROS_FIJOS para dos marcas y $d=g$. Precisamos el orden y la ausencia de aplazamientos. Sea $e$ el número de rectas de $Q$ que evitan ambas. Si $e=o(k^2)$, [TORRES_DISPERSAS](TORRES_DISPERSAS.md) da las dos listas de incrementos en orden no creciente. No hay desvío por una recta dominante porque $K=o(k)$. En §5 de esa nota ponemos inicialmente una torre en cada extremo. Mientras una torre tenga peso propio nunca muere. La primera se queda primera. Si la última baja, es la última afectada y no suelta nada a su derecha. Si no baja, las pérdidas en otras partes no la sobrepasan. Las reposiciones de §6 solo afectan unidades sueltas.

Si $e=\Theta(k^2)$, en [MT_COMPARABLE](MT_COMPARABLE.md) las alturas máximas de ambas torres y de la cadena ordinaria son $o(k)$, pues miden a lo sumo $K$ en unidades. No se requiere el aplazamiento de la situación extrema de §3 de esa nota. Se usa el mismo orden inicial y la misma regla de §5. Las franjas posteriores solo agrupan unidades. Las dos ramas bastan por subsucesiones.

El grupo de tamaño $i$ aporta $i-1,\ldots,0$ a la lista de su torre. La ordenación no creciente da la cota. $\square$

Cada corte $l$ del piso da $x<l$, $y<W-sw-l$. En particular, en el piso $s$ tenemos
$$
 z<sw,\qquad y<W-sw-\mu_s,\qquad x<W-sw-\nu_s. \tag{1}
$$

## 3. Criterio para una pared

Queremos reinsertar $p$ por el eje $x$ y $q$ por $y$ según [CUBO](../h-salto/CUBO.md). Sea $d$ la masa de $Q$ en $pq$. En cada pared usamos los grupos reales de la contracción correspondiente sobre $Q$ y medimos los cortes en $z$. Si $d>0$ necesitamos que la última clase mida al menos $d$ en ambas paredes y exactamente $d$ en alguna. Si $d=0$ no hay restricción. Así se cumplen las condiciones de la arista.

Para la pared de $p$ un corte $L$ alcanza todo el piso $s$ proyectado si
$$
 sw\le L\le sw+\mu_s .
 \tag{2}
$$
Es la cota de ambos lados del rectángulo de §2. Para $q$ se sustituye $\mu_s$ por $\nu_s$.

Cuando las clases de $u,v$ en la pared de $p$ son distintas, empezamos por una de ellas de masa $D$. Siguen grupos puramente ordinarios de tamaños a lo sumo $K$. Reservamos al menos una clase para el final. Sea $E$ la masa acumulada antes de esa reserva. Basta que
$$
 E\ge kw,\qquad D\le a+iw, \tag{3}
$$
donde $i$ es la cantidad de ordinarios sobre $pu$. En efecto, hasta $sw\le D$ sirve el primer corte por $\mu_s\ge a+(i-s)^+w$. Para $D<sw\le kw$ el primer corte suficiente se pasa a lo sumo en $Kw\le a$. Todos son propios gracias a la reserva. Se puede usar también una lista que empiece directamente por grupos ordinarios, con la sola condición sobre $E$. Para $q$ vale la regla intercambiando $u,v$ y $a,b$.

## 4. Las cuatro marcas no tienen ternas internas

Escribimos
$$
 |pq\cap Q|=\delta,\qquad |pu\cap Q\setminus\{u\}|=i,\qquad |pv\cap Q\setminus\{v\}|=j .
$$
Son cantidades de ordinarios y $d=\delta w$. En esta configuración basta elegir los nombres con $a,b\ge Kw$ y
$$
 a\ge(\delta+j-g)w . \tag{4}
$$

En la pared de $p$ ponemos primero la clase de $u$, luego las clases puramente ordinarias salvo la de $pq$, después la clase de $v$ y al final la de $pq$ cuando exista. La primera mide $a+iw$. Antes de las clases de $v$ y $pq$ tenemos $E=a+(n-\delta-j)w\ge kw$ por (4). Se cumple (3).

En la pared de $q$ ponemos primero la clase de $v$, después **todas** las clases puramente ordinarias, incluida la de $pq$ si existe, y al final la de $u$. Antes de esta última tenemos al menos $b+(n-K)w\ge nw$. La última mide al menos $a\ge d$. La pared de $p$ ya da la igualdad exigida para $d>0$.

La condición 1 de §1 da (4) automáticamente. Con tres marcas de peso al menos $Kw$ elegimos $u,v$ entre ellas de manera de maximizar $g$ para esa terna. Tomamos como $p$ la tercera. Entonces $j\le g$, de modo que (4) sale de $a\ge Kw\ge\delta w$. Esto prueba la condición 2 en este caso.

## 5. Una terna interna

### Una sola de las dos elegidas pertenece a la terna

Supongamos que $p,q,u$ están en una recta. Sea $\delta$ la cantidad de ordinarios en ella. Así $d=a+\delta w$. En la pared de $q$ se empieza por la clase de $v$, siguen todas las puramente ordinarias y se deja la de $u$ al final. La masa anterior a esa última es $b+(n-\delta)w\ge nw$. Vale el criterio para $q$ y se alcanza la arista.

En la de $p$ sean $j$ los ordinarios sobre $pv$. Colocamos las dos clases de masas $d$ y $b+jw$ en los extremos, con la menor primero. Entre ambas van todas las puramente ordinarias. La primera mide a lo sumo $a+\delta w$. La torre de $u$ tiene el grupo de $\delta$ ordinarios, si es no vacío, pues al retirar $p,q$ quedaron sobre una recta por $u$ distinta de $uv$. Antes de la última clase se llega a una masa de al menos $nw$ porque esta última mide a lo sumo $a+b$. En efecto $\delta w\le b$ y $jw\le a$. Se cumple (3) y la última clase mide al menos $d$. Esto cubre la condición 3.

### Ambas elegidas pertenecen a la terna

Ahora $u,v,q$ están en una recta y $p$ está fuera. Usamos otra vez $d=\delta w$ y $j$ para el número de ordinarios en $pv$. En la de $p$ sirve exactamente la lista de §4 bajo (4). En la pared de $q$ ponemos todas las clases puramente ordinarias primero, incluida la de $pq$ si existe. Cubren $k$ unidades. Al final va la clase conjunta de $u,v$ de masa $a+b+gw\ge d$. El criterio de §3 se cumple.

Con la condición 1 elegimos $a\ge2Kw$, con lo cual se tiene (4). Con la condición 2 la marca exterior tiene que ser una de las tres indicadas. Podemos volver a elegir las dos del núcleo como esa exterior y otra de las tres. Vale entonces el caso anterior.

En todas las ramas quedan cubiertas las dos proyecciones del núcleo y se cumple la condición de la arista. Aplicar CUBO termina la prueba. $\square$

## 6. Qué falla en los órdenes más simples

Si se pone primero la clase de $u$ pero se usa solo la cota $\mu_s\ge a$, con $i\ge2$ el primer corte $a+iw$ ya excede $a+w$ en el piso uno. Se necesita el incremento de esa torre. Otro problema aparece si se reserva la clase de $pq$ al final de **ambas** paredes sin necesidad. En ese caso habría que comprobar dos condiciones del tipo (4). Al dejar la clase de $u$ al final de la segunda pared solo se exige una.

Si las tres marcas pesadas están en la misma recta y la cuarta no llega a $Kw$, en el último caso de §5 los valores $\delta,j$ pueden ser mayores que $g$ a la vez. Por ejemplo se pueden tener $g=0$, $K\ge2$ y $K$ ordinarios en cada recta que une la cuarta marca con una de las tres. Se eligen disjuntos los tres grupos y se completan las rectas por pares. Con $a=b=Kw$ la condición (4) falla para cualquier elección de dos de las tres. Se pueden agregar más ordinarios en posición general. Es una limitación del criterio.

[Revisión independiente](REVISION_CUATRO_PESADAS.md).
