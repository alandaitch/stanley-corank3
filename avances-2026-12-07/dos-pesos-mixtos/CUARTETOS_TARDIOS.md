# Dos centros con tres niveles llenos y cuartetos tardíos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Usamos [Tríos tardíos](TRIOS_TARDIOS.md), §§1–2, y [Salto extremo](SALTO_EXTREMO.md).
En un matroide simple de rango tres, dos puntos $p,q$ tienen pesos enteros positivos arbitrarios.
Los $n$ puntos restantes forman $Q$ y tienen peso entero positivo común.
Suponemos que $Q$ tiene rango tres.
Para rango inferior sirve [Cubo](../h-salto/CUBO.md).

Sean $K,M$ los dos mayores tamaños de rectas de $Q$, contando repeticiones.
Ponga $k=n-K$.
Los rayos de cada centro son sus grupos en $Q$.
El común tiene tamaño $d$.
Elija los nombres para que $p$ tenga un rayo de tamaño máximo $A$ entre ambos.
Separe ese rayo y llame $P$ a los tamaños de los otros rayos de $p$.
Sea $S$ la lista de tamaños de los rayos de $q$ fuera del común.

Si $A=K$, el rayo separado es la recta final $L_0$.
Si $A<K$, elija cualquier recta de tamaño $K$ como $L_0$.
Llame secundarias a las demás rectas de $Q$ y $E$ a su cantidad.
Quite de las secundarias los rayos de $P$ de tamaño al menos dos.
Queda la lista $\mathcal D$ de Tríos tardíos.
Quite además los rayos de $S$ de tamaño al menos dos.
Llame $Y$ a los tamaños que quedan.
Ponga, para $i\ge1$,
$$
 z_i(F)=\sum_{a\in F}(a-i)^+,\quad
 D_i=z_{i+1}(S)+z_{i+1}(Y),\quad
 R_i=D_i+z_{i+1}(P),\quad \beta_i=D_i-D_{i+1}.
$$

**Teorema candidato asistido por cómputo.**
Si $D_4<k$, el vector $h$ del dual de la expansión es una O-sucesión pura.
El cómputo verifica desigualdades enteras del §6.
No se recorren las geometrías en esa prueba.

Por Tríos tardíos basta el caso
$$
                         D_3\ge k>D_4.
$$
En particular $K\ge M\ge5$ y $k\ge M-1$.
La última cota usa que dos rectas distintas comparten como máximo un punto.
Construimos primero para peso uno en $Q$.

## 2. Dos formas de aislar el salto

Como en Tríos tardíos, tomamos $k$ pisos de masas $n-s$ para $1\le s\le k$.
Buscamos composiciones con $R_i$ partes de tamaño al menos $i+1$ en total.
Cada corte interior $x$ del piso siguiente requiere un corte actual en $x$ o $x+1$.
Llamaremos ventana a esta condición.

Reserve dos partes extremas en cada piso.

- Para $u_s$ use la regla de Tríos tardíos.
  Ordene de mayor a menor todos los valores $2,\ldots,a-1$ de cada $a\in P$.
  Agregue un uno si la lista tiene términos.
  Complete con ceros y omita la parte inicial cuando valga cero.
  Sea $\xi\le1$ la cantidad de unos así reservados.
- Para $v_s$ ordene de mayor a menor los valores $5,\ldots,a-1$ de cada $a\in S$.
  Añada los de $Y$ ordenados igualmente y complete con cuatros.

La primera lista cabe por Tríos tardíos.
La segunda usa $D_4<k$ entradas antes del relleno.
Cada extremo mide a lo sumo $M-1$.
El primero baja cero o uno en cada paso.
El segundo también, salvo un posible salto ascendente tras $\tau=z_5(S)$.

El espacio intermedio es $[u_s,B_s)$, con $B_s=n-s-v_s$.
Para ver que cabe, note que $v_s\le k-s+4$.
Cada tramo no vacío termina descendiendo hasta cinco.
Esto basta si $u_s\le K-4$.
Si $j=u_s\ge K-3$, entonces $j\ge2$ y $s\le z_j(P)$.
Con $A=K$ resulta $n-s\ge K+j$.
Con $A<K$ hay al menos $K-1$ rayos en $P$ por las intersecciones con $L_0$.
Descontar $j$ de un rayo y uno de los otros da $n-s\ge A+j+K-2$.
Ambas cotas bastan.

El extremo $B_s$ nunca crece.
Defina
$$
       C_s=n-s-\max_{j\ge s}v_j=\min_{j\ge s}(B_j+j-s).
$$
Así $C_s$ baja cero o uno y $u_s\le C_s\le B_s$.
Usamos dos opciones.

- **Costura.** Divida el piso en las franjas $[u_s,C_s)$ y $[C_s,B_s)$.
- **Recorte.** Use solo $[u_s,C_s)$ para los cuartetos y tríos.
  Recupere todo el espacio intermedio al colocar las parejas.

Cada frontera de cada franja baja cero o uno por paso.
La única excepción posible es la desaparición de la segunda franja tras $\tau$.
Entonces $C_\tau=B_{\tau+1}+1$.
Ningún corte amenazado estrictamente dentro de la segunda franja existe en el piso siguiente.
En efecto, todos sus índices interiores superan $B_{\tau+1}$.

Tras las reservas faltan exactamente
$$
        t=D_3-k\ \text{cuartetos},\quad \beta_2\ \text{tríos},\quad
        \beta_1\ \text{parejas},\quad E-\xi\ \text{unidades}.
$$
Cada secundaria de tamaño $j$ aporta una parte de cada tamaño entre uno y $j-1$.
La suma de sus tamaños cuenta sus parejas.
Restando las reservas resulta
$$
 \sum_s(B_s-u_s)=4t+3\beta_2+2\beta_1+E-\xi,\qquad
                  t<\beta_3\le\beta_2\le\beta_1.                      \tag{1}
$$

## 3. Orden de las fusiones

Parta de unidades en el espacio intermedio.
La ventana vale inicialmente por el descenso de $u_s$ y la monotonía de $B_s$.
Una fusión de longitud $a$ desde $x$ elimina los cortes $x+1,\ldots,x+a-1$.
Solo amenaza los índices $x+1,\ldots,x+a-2$ del piso siguiente.
Esos índices podrían perder ambos cortes de apoyo.
No surgen otras amenazas porque se conserva el corte entre fusiones distintas.
Una pareja no amenaza ningún índice.

### Cuartetos

Pague los $t$ cuartetos desde el último piso hacia el primero.
En cada franja usada colóquelos consecutivamente desde su extremo izquierdo.
Llene cada piso antes de pasar al anterior.
Llame $f$ al primer piso con cuartetos en la numeración ascendente.
Si $t=0$, ponga $f=k+1$.

En cada franja de cada piso $s>f$ quedan hasta tres unidades al final.
Fusione el resto de tres en cualquiera de estos casos.

- Hay un cuarteto en esa franja del piso $s$.
- Un cuarteto del piso anterior exige la fusión para cubrir sus dos amenazas.

Veamos por qué basta.
Un cuarteto desde $x$ amenaza $x+1,x+2$.
La siguiente franja llega al menos hasta $x+3$, salvo la desaparición explicada.
Si su origen baja uno, ambos índices son interiores del cuarteto desde $x-1$.
Si queda fijo, son interiores del bloque desde $x$.
Ese bloque será un cuarteto o el resto de tres que fusionamos.

El número de tríos así puestos no supera $t$.
Cada trío con cuarteto en su franja se carga al primer cuarteto de esa franja.
Sin cuarteto se carga al del piso previo que lo exigió.
En este último caso los anchos respectivos son cuatro y tres, con origen fijo.
La franja previa de ancho cuatro no pudo recibir un trío.
Las cargas son distintas.
Se pueden agregar más tríos posteriores según la precisión del §4.

### Tríos anteriores

Distribuya los demás tríos desde $f-1$ hacia el primer piso.
En cada franja proponga todos los bloques consecutivos de tres desde el origen.
Solo en $f-1$, si $f\le k$, descarte algunas propuestas.
Descarte la propuesta desde $x$ si $x+1$ termina un cuarteto en $f$.
Use todas las propuestas admitidas de cada piso antes de pasar al anterior.
En el último piso utilizado tome las necesarias desde la izquierda.

Cada amenaza desde un trío es un solo índice.
Dentro del tramo anterior a $f$, cae en el interior de la propuesta siguiente correspondiente.
En efecto, el origen baja cero o uno.
Si la propuesta no cabe, queda un resto terminal de dos, con ese índice interior.
Si se descartó, hay tres unidades libres y el índice es interior.
Si se admitió, tuvo prioridad sobre el trío que amenaza el índice.

Al pasar a $f$, la amenaza cae dentro de un cuarteto o entre unidades libres.
El descarte evita precisamente los extremos derechos.
El origen nuevo queda estrictamente antes del índice y la franja avanza suficientemente.
Estas afirmaciones excluyen siempre la desaparición de la franja.
En ese caso no hay nada que cubrir.

Después de $f$, una amenaza de trío cae dentro de un cuarteto o un resto.
El índice ocupa la posición uno o dos módulo cuatro respecto del nuevo origen.
Está estrictamente antes del extremo.
Si no está cubierto, queda dentro de un resto libre de dos o tres.

### Parejas

Para cada amenaza todavía presente fusione las dos unidades que la rodean.
En un mismo piso las amenazas de tríos distintos distan al menos tres.
Por ello las parejas obligatorias son disjuntas.
Además, su cantidad no supera $\beta_2\le\beta_1$.
Complete con parejas disjuntas en las corridas libres, sin mover lo ya fusionado.
Con el recorte incorpore ahora todas las unidades de $[C_s,B_s)$.
Con la costura conserve la separación de franjas.
No aparece una nueva amenaza.
Esto prueba la ventana, sujetándose a las capacidades siguientes.

## 4. Capacidad de cada relleno

Ponga $X=E+2\beta_1$.
En la costura, sea $L$ una cota del número de pisos con segunda franja positiva.
Puede usarse
$$
 L=\begin{cases}
 0 & M\le6,\\
 \lfloor k(M-5)/(M-1)\rfloor & M\ge7 .
 \end{cases}
$$
En efecto, se necesita un salto estricto de $v$ para tener segunda franja.
Solo ocurre con $M\ge7$.
Cada rayo de $S$ de tamaño $a\ge6$ ocupa al menos $a-1$ puntos fuera de $L_0$.
Estos rayos son disjuntos.
Por tanto $\tau\le L$ para $M\ge7$.
La segunda franja mide a lo sumo $(M-6)^+$, pues $v_s\ge5$ antes del salto.
Para el recorte usaremos la cota
$$
 \sum_s(B_s-C_s)\le O:=
 \max\left(\{0\}\cup
  \left\{\left\lfloor\frac{k}{a-1}
      \sum_{i=5}^{a-1}(M-1-i)\right\rfloor:6\le a\le M\right\}\right).
$$
Se obtiene de los mismos rayos, sumando sus costes máximos antes del salto.

Escriba $J_i=\min(i,(M-6)^+)L$ para la costura.
Para el recorte escriba $J_i=O$.
Son suficientes estas desigualdades para cuartetos y tríos.
$$
\begin{aligned}
 X+3\beta_2 &\ge 3k+J_3+1,                                            \tag{2}\\
 X &\ge
 \begin{cases}
       2k+J_2+1 & t=0,\\
       2k-2+J_2+n-f-4 & t>0 .
 \end{cases}                                                         \tag{3}
\end{aligned}
$$

Para (2) reste de (1) hasta tres unidades por piso al dividir por cuatro.
Descuente además $J_3$ por segunda franja o recorte y una unidad por $\xi$.
Si $t=0$ la misma cuenta con dos unidades por piso prueba (3).

Suponga $t>0$.
Descuente primero los $4t$ lugares de los cuartetos.
En los pisos posteriores a $f$, los restos de tres fusionados pagan tríos.
Los restos de tres no fusionados son posibles solamente en franjas de longitud tres.
Para controlar también esos restos, use la siguiente precisión de la regla del §3.

Después de la primera tanda de tríos, fusione los demás restos de tres disponibles.
Deténgase al pagar todos los tríos pedidos.
Las nuevas amenazas de trío se cubren igual, por fusión o pareja.
En particular, una amenaza que caiga en un resto libre tiene espacio para la pareja.
El extremo derecho de la franja baja como máximo una unidad.
Si se agota el pedido, terminamos con los tríos.
Si no, cada resto posterior a $f$ deja a lo sumo dos unidades.

En los pisos anteriores a $f$ reste dos unidades por piso por redondeo.
En los posteriores descuente las dos unidades recién justificadas.
La pérdida conjunta adicional por segunda franja o recorte está acotada por $J_2$.
Sea $m\ge1$ el número de cuartetos en $f$.
Perdemos allí a lo sumo $n-f-4-4m$ unidades libres.
Los descartes en $f-1$ quitan como máximo $3m$ lugares para tríos.
En total, fuera de los cuartetos, el descuento es a lo sumo
$$
 2(k-1)+J_2+n-f-4-m.
$$
Como $m\ge1\ge\xi$, (1) y (3) garantizan los tríos.

### Parejas

Cada corrida libre pierde a lo sumo una unidad al dividir por dos.
Separar dos tramos puede aumentar la pérdida real en dos unidades.
Usaremos directamente que cada pareja fija agrega a lo sumo una corrida al conteo.

En cada franja empiece por la izquierda, incluyendo el último piso utilizado.
Salvo los descartes, queda una sola corrida libre a la derecha de lo usado.

En la transición $f-1,f$, cuente una corrida adicional por propuesta descartada.
Estas tres unidades pueden tener una pareja obligatoria y queda a lo sumo una unidad.
Agregue otra corrida por cada pareja obligatoria en $f$.
Cada una se carga a una propuesta usada en $f-1$.
En total agregamos a lo sumo
$$
                         \lfloor(n-f-3)/3\rfloor
$$
corridas, porque $B_{f-1}\le n-f-3$.
Sin transición no se necesita esa pérdida adicional.
La cota sigue siendo no negativa para $f=k+1$.

Cada franja restante tiene una corrida como máximo antes de colocar las parejas obligatorias.
En la zona anterior, la pareja obligatoria ocupa un resto completo de dos.
En la posterior, solo podría estar dentro de un resto de dos o tres.
Dentro de la franja sigue quedando una unidad como máximo.
Por tanto, para la costura basta
$$
                      E\ge k+1+L+\lfloor(n-5)/3\rfloor .                \tag{4}
$$
En efecto, $\xi\le1$ y $f\ge2$ cuando hay transición.

Para el recorte consideremos las unidades recuperadas.
En general se unen a la última corrida.
Solo una pareja obligatoria interior puede dejar otra corrida antes de ella.
Esto exige un resto de tres con la pareja ocupando las dos últimas posiciones.
En la zona posterior a $f$ solamente ocurre con una franja completa de ancho tres.
Si hubiera algún cuarteto, el resto de tres se habría fusionado desde el principio.
La amenaza de trío que obliga la pareja exige un descenso del origen $u_s$.
Por tanto hay a lo sumo $M-1$ casos.
Además se necesita $C_s<B_s$, lo que da a lo sumo $O$ casos.
Entonces $s\le L$ y $C_s-u_s\ge n-L-2(M-1)$.
El coste adicional queda acotado por
$$
            G=\min(O,M-1)\,\mathbf1_{\{n-L-2(M-1)\le3\}} .
$$
En la transición ya contamos las corridas adicionales.
En la zona anterior ordinaria las parejas obligatorias ocupan el resto entero.

Para afinar, cuente los pisos $s>f$ con $C_s=B_s$ y anchura par.
No pierden unidades.
El resto es cero o dos y solo cabe la pareja prevista.
Las anchuras $C_s-u_s$ decrecen exactamente uno salvo en a lo sumo $2M-6$ pasos.
En efecto, $u$ desciende a lo sumo $M-1$ veces.
El máximo del sufijo de $v$ desciende a lo sumo $M-5$ veces.
Divida los pisos posteriores en hasta $2M-5$ tramos de descenso unitario.
Hay al menos $\lceil(k-f-(2M-5))/2\rceil$ anchuras pares.
Excluya hasta $O$ por recorte estricto.
Así basta, para el recorte,
$$
 E\ge k+1+\lfloor(n-f-3)/3\rfloor+G
       -\left(\left\lceil\frac{k-f-(2M-5)}2\right\rceil-O\right)^+ .    \tag{5}
$$
Estas cuentas consideran las unidades libres junto con las parejas obligatorias.
Después de cubrir los tríos, hay $2\beta_1+E-\xi$ posiciones para ambos.
Las pérdidas acotadas dejan al menos $2\beta_1$ posiciones emparejadas.
Se pueden omitir las parejas no obligatorias que sobren.

## 5. Presupuesto y paredes

Ponga
$$
 T=k(k-4+K-M)+M+4,\qquad b=\left\lceil\frac{k}{M-4}\right\rceil .
$$
Se tienen las cotas
$$
\begin{aligned}
 E&\ge E_0=\max\left(n-1,(K-1)(M-1)+1,\left\lceil T/20\right\rceil\right),\\
 \beta_1&\ge\beta_2\ge\beta_3\ge b,\\
 X&\ge X_0=\max\left(E_0+2b,\left\lceil(T+7E_0)/9\right\rceil\right).      \tag{6}
\end{aligned}
$$
Las dos primeras cotas de $E$ vienen del Lema 1 de [D′](../../continuacion-2026-11-27/informe.md).
Además $D_3=k+t\le(M-4)\beta_3$.
Para las otras cotas use Tríos tardíos, §4.
Los pares de las secundarias de $P$ no superan $(K-1)k/2$.
Las de $\mathcal D$ cubren por tanto al menos $k(K+k)/2$ pares.
Para $2\le j\le M$ vale
$$
 \binom j2\le1+9\mathbf1_{j\ge3}+\frac{M+4}{2}(j-5)^+.
$$
Esto se comprueba hasta cinco directamente y después factorizando $\binom j2-10$.
Sumando y usando $D_4\le k-1$ se obtiene $2E+18\beta_1\ge T$.
De aquí se deducen (6) porque $\beta_1\le E$.

Para la costura probamos simultáneamente (2), (3), (4) usando $E_0,X_0,b$.
En (3) usamos la cota superior $2k+J_2+n-6$ independiente de $f$.
Esto basta siempre que $E_0\ge6k+K+1$.
Si $K\ge2k+2$, alcanza $E_0\ge4(K-1)+1$.
En otro caso $6k+K+1\le8k+2$.
Para $k\ge165$ alcanza $k(k-4)/20$.
Con $k\le164$ y $M\ge34$ alcanza $(K-1)(M-1)+1$.
Para verlo use $(K-1)(M-1)-K\ge(M-1)^2-M>6\cdot164$.

Solo resta comprobar el dominio del §6.
Cuando estas cotas de costura no bastan usamos el recorte.
Primero comprobamos (2), sin conocer $f$.
Con los cuartetos ya distribuidos obtenemos
$$
       t\ge t_*=\mathbf1_{\{f\le k\}}
             +\sum_{s=f+1}^k
                 \left\lfloor\frac{(n-s-2(M-1))^+}{4}\right\rfloor .
$$
Esto vale porque cada franja posterior quedó llena de cuartetos salvo el resto.
Actualice las cotas en (6) mediante
$$
 b'=\max\left(t_*+1,\left\lceil\frac{k+t_*}{M-4}\right\rceil\right),
 \quad E'=\max(E_0,b'),\quad
 X'=\max\left(E'+2b',\left\lceil(T+7E')/9\right\rceil\right).
$$
En efecto, $\beta_3>t$.
El control verifica (3) y (5) para todos los posibles $f$, incluido $k+1$.

**Pegado.**
Cada piso tiene al menos dos partes porque $v_s\le M-1<n-s$.
Las composiciones cumplen el balance y la ventana.
El Lema 0 de [Rayos](../../avances-2026-11-29/rayos/RESULTADO.md) certifica el núcleo $Q$.
Use el pegado de Tríos tardíos, §5, con umbrales dos y cinco.
Las partes extremas no cambiaron en los tramos altos de las torres mixtas.
Así quedan cubiertas las esquinas deficientes.
En los tramos bajos bastan partes de tamaños respectivos al menos uno y cuatro.
Los largos formales son $n-A$ y $n-d$.
Alcanza la segunda pared cuando $d>0$.
Para $d=0$ se omiten sus columnas vacías.
Dilate por el peso común y aplique Cubo.
Esto concluye la prueba candidata. $\square$

## 6. Verificación finita

El dominio restante de (6) cumple
$$
 5\le M\le33,\qquad M-1\le k\le164,\qquad M\le K\le2k+1 .
$$

El [programa](control_cuartetos_tardios.py) generó este [registro](cuartetos_tardios.log).
Usé Python 3.12 con aserciones.
Se recorrieron 703395 ternas $(M,k,K)$.
Para 703239 bastaron las cotas de costura.
Para las 156 restantes se comprobaron las del recorte, incluyendo 4306 posiciones de $f$.
Este recorrido es la única parte asistida de la prueba.

**Datos adicionales.**
El mismo programa genera perfiles numéricos sin exigir que provengan de geometrías.
Usa los costes reales de las franjas cuando sirven para reducir el redondeo.
Verifica las composiciones, el histograma y todas las ventanas, después de filtrar por capacidad.
Estos controles no intervienen en la prueba.

| Variante | Perfiles | Salto | Con descarte | Con pareja obligatoria |
|---|---:|---:|---:|---:|
| Costura | 6445 | 4151 | 5941 | 6365 |
| Recorte | 7763 | 4975 | 7154 | 7673 |

**Límite.**
Al introducir bloques de cinco, cada uno puede amenazar tres índices consecutivos.
La transición del §3 solo necesita reemplazar un trío por una pareja.
Falta controlar todas las longitudes en una misma construcción.
