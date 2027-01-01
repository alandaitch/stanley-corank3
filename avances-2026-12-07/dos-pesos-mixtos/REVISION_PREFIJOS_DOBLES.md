# Revisión de dos prefijos para las paredes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé la nota [Prefijos dobles](PREFIJOS_DOBLES.md).
Las dos cadenas pertenecen al mismo tablero de [D′](../../continuacion-2026-11-27/informe.md) con todas las rectas secundarias de $Q$.
Por ello $R_i$ incluye también los rayos contados en $P$ y $S$.
La cota $s\le J$ usa que, si una de esas rectas tuviera el tamaño de la recta final, se eligió como final el rayo separado de $p$.
Entre dos centros, el único rayo que podría contarse dos veces es el común, omitido de $S$.

### Etiquetas y diferencias

Al promediar los dos límites para $E$ en (3), con $K=J+2$ en el lado derecho, se obtiene incluso $k/2+\binom J2+2J+3/2$.
La cota (4) alcanza para el argumento final.

Los $R_i$ disminuyen estrictamente hasta llegar a cero.
Las ofertas $c_i$ solo pueden coincidir en $k$ y su mínimo con los $R_i$ conserva esa propiedad.
Hay suficientes filas de esos largos exactos salvo la eventual segunda del nivel uno, que entonces se resuelve en una única ronda.
El criterio $R_i\ge 2k-i$ selecciona un prefijo entre los $s$ índices.
Para cualquier resto positivo después de la primera ronda tenemos $R_i>k-i$.
Así $\beta_i\ge 2i+1$ por (3), y al descontar una pérdida de hasta $i$ en la diferencia con el nivel anterior queda una diferencia estricta.

Para (5), si $r\le w$ basta contar las copias restantes de $k$.
Si $r>w$, después de quitar $s+1$ de las filas mayores todavía hay $w+1$ de largo $k$.
En el peor caso se necesitan además $r-w$ filas de largos $k-1,\dots,k-r+w$.
Todas las etiquetas posteriores a $s$ están por debajo de ese intervalo.
Si quedara una única copia de $k$ con $r>0$, necesariamente $s=J=K-2$ y todos los retiros anteriores fueron de largos $k$.
De aquí $f_0-f_1\le1$.

Cuando $r\ge2$, el nivel $r-1$ tiene resto mayor que $k$ incluso si el de $r$ solo llega a $k-r$.
Por tanto solo el último pago forzado podría ser menor que su fila.
En ese caso todos los niveles siguientes salen, usando el salto mínimo $r+2$ de las necesidades si el siguiente está activo.
En la parte ordinaria las ofertas comprimidas bajan cero o uno y los restos positivos bajan estrictamente.
Cada salida puede tomar la menor fila suficiente, por intercambio con cualquier asignación de las filas $f_i$ correspondientes.
Cuando $r<s$ todos los índices entre $r+1$ y $s$ dan su resto completo o cero.
Así vale la cota solicitada para $\mu$.

En (6) cada pago regular posterior a la primera ronda e inferior a $k$ satisface el conteo de filas restantes usado en D′.
Para un pago forzado $f_i<k$ basta la unicidad de los largos inferiores.
Si $a=v-2i$, el exceso del doble del miembro izquierdo para $l=a+1$ sobre el doble del derecho es $ia(a-1)+4a+2>0$.
La pérdida excepcional de la segunda ronda es a lo sumo $i$ y, si es positiva, ya se contó una de sus unidades en $l$.
La pérdida total no excede $i+l+i-1\le v-1$.
Esto impide que permanezca un nivel positivo por encima de otro agotado.

### Desperdicio

En la primera ronda el coste nulo usa que se continúa a una segunda.
Las filas regulares inferiores a $k$ forman un intervalo consecutivo de largos.
Las mayores omitidas tienen dos posibles procedencias, las copias de $k$ y el salto entre los índices $s$ y $s+1$.
La suma que las acota es $K-w'-1=r+1$.
Para $r=0$ no hay fila regular por debajo de $k$.
Para $r>0$ se ocupan todas las mayores omitidas en los pagos especiales de la segunda ronda antes de cualquier cálculo ordinario.

En esos pagos el exceso de la copia de nivel uno es a lo sumo uno y el nivel $r$ puede perder a lo sumo $r$, con la cota conjunta de dos si $r=1$.
Después de esa etapa, una fila libre grande solo puede tener por debajo filas libres o reservas.
Eso permite cargar tanto los largos intermedios en un pago comprimido como los descartados al buscar la menor fila suficiente en una salida ordinaria.

En la ronda hipotética de fallo las reservas son a lo sumo $J-p'$ porque cada una procede de una salida y el nivel uno sigue activo.
La cantidad de cargos de la reserva $\ell$ antes de la primera ronda con pocas filas mayores es a lo sumo $z'-\ell$, pues solo provienen de otras salidas.
Desde allí se cobran como mucho las $p''$ filas mayores aún libres, incluidas las que sigan libres al fallar.
La suma no supera $J-\ell$.
Así al área libre se añade el desperdicio con la cota del §4 y la demanda ponderada sería no positiva.
No hay fallo.

### Paredes y aplicación

El orden de los ladrillos con $\lambda$ al comienzo y $\mu$ al final mantiene ambos extremos mientras están vivos.
Si el último baja, es precisamente la última pérdida y no se antepone ni agrega ninguna unidad a su derecha.
La misma regla de D′ conserva los cortes con desfase cero o uno.
Para cualquier índice exigido del lado de $P$,
$$
                n-A-i-1\le k+w-i-1
$$
por $A\ge s+2$.
Al tomar parte positiva y truncar en $k$ basta la cota de (2).
En el otro lado alcanza $\lambda$ por la primera desigualdad de (1).
Las dos paredes constan de descensos completos y las columnas omitidas al final cuando $d=0$ tienen altura cero.
Se aplica el criterio de [Cubo](../h-salto/CUBO.md).

En un plano de orden $m$ las rectas ajenas a ambos centros son $m(m-1)$.
Tras elegir la final queda una menos.
Las $2m$ rectas que pasan por un único centro pierden un punto y la común pierde dos.
En $P$ hay $m-1$ rayos de tamaño $m$ y el común.
Esto confirma las dos cuentas para $D$ y $R$ del §6.
Con tres rectas disjuntas se tiene $R_{h-2}=2$ y las dos orientaciones fallan como se indica.

## 2. Control independiente

Preparé el [programa](revision_prefijos_dobles/control.py) y su [registro](revision_prefijos_dobles/control.log) antes de consultar el programa del autor.
La entrada es una muestra reproducible de restricciones de planos proyectivos sobre cuerpos de 3, 5, 7 y 11 elementos.
Se mantienen como centros los puntos impropios horizontal y vertical.
La cuenta de $C_i$ se hace construyendo las palabras de descensos y buscando la última aparición, antes de truncar el resultado en $k$.

Para 8.767 elecciones de longitud de prefijo construí todas las cadenas y comprobé la disponibilidad real de filas.
Hubo 3.406 casos con $\lambda_s<k$ y 225 con $\mu_r$ menor que el límite de filas de (5).
En 2.241 casos usé además el prefijo determinado por los rayos y se cumplieron las hipótesis de las paredes.
Verifiqué los histogramas de partes, la preservación de cortes entre pisos y todas las alturas de las dos proyecciones.
En 1.442 de esas pilas se tuvo $r<s$.

## 3. Segunda vuelta

Releí las dos ofertas, la clasificación de salidas de la primera ronda y el intercambio entre filas de longitud repetida.
En el programa del autor la primera ronda extrae las longitudes exactas antes de tomar la copia adicional del primer pago.
En la segunda, las ofertas de los índices forzados se sustituyen por largos libres antes de calcular el resto del prefijo.
Las salidas ordinarias usan la menor longitud suficiente.
El cálculo de las composiciones proyectivas mantiene los extremos al perder unidades y controla todos los cortes internos.

Reproduje los dos registros sin diferencias, incluidas las 36.444 ejecuciones de perfiles numéricos y los 2.072 pisos proyectivos del control del autor.
Esos perfiles auxiliares no requieren planos proyectivos de todos los órdenes usados.
La prueba a mano no depende de los dos programas.
No encontré objeciones.
