# Tabla con una fila B antes de las tres A

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sean `m≥3`, `n=m−1`, `K=⌊m/2⌋`. Fijá n marcas entre las columnas, incluidas dos distintas h y e. Las cargas p son enteras no negativas de suma `n(n+1)/2`. En h se admite cualquier carga `0≤q≤n`, en las otras columnas a lo sumo K. Se dispone de una de estas dos opciones.

* **Final independiente.** Se distingue una columna no marcada de carga uno.
* **Final compartido.** La carga de e es positiva y se reserva uno de sus usos.

**Lema.** Hay un orden con h primero y e última marca. En la primera opción la columna distinguida va después de e, en la segunda e es la última columna. Existen una fila X de n unos y filas inferiores de `n−1,…,1` unos con las cargas de columna dadas. Escribí M para la fila indicadora de las n marcas. En cada prefijo se cumple lo siguiente.

1. La suma de M menos la de X es cero o uno. La columna final se usa en X.
2. M seguida por las filas inferiores se entrelaza en el sentido del [lema original](../virtual-extension/RESULTADO.md). Cada fila supera a la siguiente en cero o uno.

M no se incluye en las cargas. En particular h se usa en al menos las primeras `max(0,q−1)` filas inferiores. Si `q>K`, X usa h y el número de esas filas es exactamente `q−1`.

## 1. Los huecos

Reservá un hueco terminal de carga uno solo para X, según la opción dada. Escribí r para la carga restante de e. Entre las n marcas hay `n−1` huecos cerrados ordinarios. Una marca puede contribuir solo a los huecos que toca. Cuando el final es compartido y `r>0`, el último hueco ordinario debe contener una carga positiva distinta de e para que X no repita e. Llamaremos a esto la reserva.

Para `m=3` hay un solo hueco ordinario, entre h y e, de carga dos después de quitar la unidad terminal. Repartí sus dos usos entre X y la única fila inferior. La reserva es automática porque si e comparte el terminal su carga restante es cero. En adelante `m≥4`.

Si `q>K`, aislá h en el primer hueco ordinario, sin otras cargas. Escribí `a=1` si se aisló h y `a=0` en otro caso. Quedan `N=m−2−a` huecos regulares, de carga total `n(n+1)/2−1−a q`. Su media es `(m+1)/2` para `a=0` y al menos `m/2` para `a=1`. Para un solo regular el reparto es forzado y su carga es al menos dos. Cuando hace falta la reserva, hay otra columna positiva en él porque `r≤K−1`. En este caso la carga es `(m+1)/2` si `a=0` y `m/2` si `a=1`.

Para `N≥2` formaremos un doble final con dos marcas y un grupo individual por cada marca regular restante. Cada marca individual va en el extremo izquierdo de su hueco. El doble ocupa ambos extremos del último hueco. Cuando h no está aislada, debe ocupar el extremo libre opuesto a e.

**Sin reserva y con h no aislada.** Hacé el doble con la marca interior mínima y el menor de los dos extremos h y e. Si se forma con h, reflejá solo los huecos ordinarios para hacer el ajuste con el doble al final y al terminar devolvelos a su orientación original. El doble contiene una mínima global y su diferencia con todos los individuales es a lo sumo K desde el inicio. Distribuí las columnas no marcadas en orden decreciente, una por vez al grupo de menor carga. El rango se conserva.

**Con h aislada o con reserva.** Hacé el doble con e y una marca interior. Si no hay reserva, o si todas las interiores tienen carga positiva, usá para ello una marca interior de carga mínima y llamá y a esa carga. Si hay reserva y hay una marca interior de carga cero, elegí como y la menor carga positiva entre todas las interiores y las columnas no marcadas aún disponibles. Si y es de una marca, elegí esa marca. Si es de una columna sin marca, poné en el doble una marca de carga cero y esa columna. Existe una carga positiva para y, pues las cargas de h y e solas sumarían a lo sumo `n+K<n(n+1)/2` para `m≥4`.

El doble empieza con carga `r+y`. Distribuí las columnas no marcadas restantes en orden decreciente, una por vez al grupo regular de menor carga. El mínimo regular final l es al menos y. En efecto, si `l<y`, las marcas individuales distintas de h empiezan con carga al menos y, salvo posibles ceros cuando y se eligió entre todas las columnas positivas disponibles. Esas marcas positivas no reciben nada mientras el mínimo sea menor que y, y las de carga cero reciben a lo sumo una columna, de carga al menos y. El doble tampoco recibe nada. Si el mínimo queda en cero, todas las adiciones partieron de cero, de modo que ningún individual supera K. Como y es positivo y quedaron ceros, en este caso hay reserva y `r≤K−1`. La suma a lo sumo `(N−2)K+2K−1=NK−1` contradice la cota de la media. Si `0<l<y`, el mínimo solo puede ser h sin aislar. En esta variante hay entonces reserva, con `r≤K−1`. La suma a lo sumo `l+(N−2)K+2K−1≤(N+1)K−2` vuelve a ser insuficiente.

Sean l y H el mínimo y el máximo regulares finales. En todas las variantes `H−l≤K`. En las que usan `l≥y` esto vale para el doble inicial y para todo individual inicial. Cada adición parte de un mínimo a lo sumo l y suma a lo sumo K. En la primera variante el rango se conserva en cada adición. En particular `l>0` por la cota de la media.

## 2. Ajuste de los extremos regulares

Si `a=0` y m es impar no hace falta ajuste. Tampoco si `a=1`, m es impar y `l≥K`. En los demás casos solo hay que intervenir si `H=l+K`. Entonces `l<K`. Para m par, con `l≥K` un máximo `l+K` daría suma regular al menos `NK+K`, mayor que la disponible en cualquiera de los dos casos.

Todo máximo individual empezó en l y recibió una columna de carga K. En efecto, el mínimo en el momento de cualquier adición es a lo sumo l, y las K llegaron primero, sin poder sumarse a cero para formar l porque `l<K`. Cuando hay un máximo así, todos los mínimos también empezaron en l, pues ya tenían carga l al incorporarse aquella K y hasta entonces solo llegaron columnas K.

Emparejá máximos con mínimos, agotando uno de los extremos. Para `a=0` excluí el doble. En una pareja de individuales dejá la columna K en el alto y trasladá una unidad de su marca al bajo. Van contiguos en orden bajo, alto, de modo que la marca del alto toca ambos huecos. Si la pareja contiene el individual obligado a ir primero, dejalo como bajo. Para ello se puede pasar previamente la columna K al otro, pues ambas marcas tenían carga l. Los grupos ajustados quedan estrictamente entre l y H. Si `a=0`, el rango se redujo o uno de los extremos se alcanza a lo sumo una vez.

Para `a=1` se incluye el doble si hace falta. Detallamos esa pareja. El otro miembro es un individual. Si el doble llegó al máximo desde su carga inicial sin adiciones, `r+y=l+K` implica `r=K`, `y=l`. En tal caso y es una marca, y puede pasar una unidad al individual contiguo por la izquierda. No había reserva. En los demás casos los dos grupos empezaron en l y uno recibió la columna K. Vale por la misma razón que para los individuales. Redistribuí esa K y las dos marcas interiores como sigue.

* Si y es una columna no marcada, colocá la K en el doble en vez de y. El individual recibe y. Las nuevas cargas son `r+K` y `l+y`. Aquí `r>0` y `0<y<l`.
* Si y es la carga de la marca interior y `r>0`, intercambiá esa marca con la individual de carga l. Dejá la K en el individual. Las cargas son `r+l` y `y+K`, ambas interiores pues `y<l<K`. Esto admite `y=0`.
* Si `r=0`, la marca interior del doble pesa l. Poné la K en el doble y trasladá una unidad de aquella marca al individual contiguo por la izquierda.

Así con `a=1` el rango regular baja a lo sumo a `K−1` cuando se hace el ajuste. En las dos primeras alternativas la reserva se conserva. Las transferencias desde el doble solo se hacen cuando no se necesita reserva.

## 3. Cotas de flujo

Los huecos, incluido el terminal, deben estar mayorizados por `n,…,1`. Si una selección de t huecos supera `t(2n−t+1)/2`, podemos elegir los t mayores y excluir el terminal de carga uno. Llamá k al número de huecos aislados h en la selección, cero o uno. Como `q≤n`, se necesita `t>k` y

```
2H ≥ 2n−t−k+2.
```

Fuera quedan la unidad terminal y `z=n−t−1` huecos. Basta que estos z sumen al menos `z(z+3)/2`, lo que descarta toda infracción. Si quedó afuera el aislado, pesa `q≥K+1` y cumple `2q≥z+3`. Para los regulares alcanza `2l≥z+3`. Esta desigualdad se deduce de la anterior si el rango es a lo sumo `K−1`, y también para m impar con `k=0` y rango K. Para m impar con `k=1` y `l≥K`, se usa `t≥2` y por tanto `z≤2K−3`.

Solo queda `a=0` con m par y rango K. La misma cota da `2l≥z+2`. Una infracción fuerza `2l=z+2`, así que z y `N−z=t` son pares positivos. La media de los z menores debería ser inferior a `l+1/2`, y la de los t mayores superior a `H−1/2`. Se necesitarían al menos dos mínimos y dos máximos, contradicción con el ajuste.

## 4. Recuperar las filas

El [flujo del lema original](../virtual-extension/RESULTADO.md) produce una matriz binaria de usos de huecos con filas de tamaños `n,n−1,…,1`. X es la primera y usa todos los huecos. En el último ordinario, si hay reserva, asignale primero una columna positiva distinta de e. Cada unidad transferida se asigna a una fila en el bajo y los restantes usos de esa marca a filas distintas de la elegida en el alto. Hay suficientes filas en el alto porque contiene además una columna K. Las parejas son disjuntas. Completá los huecos con sus columnas restantes. La unidad terminal se asigna a X. La reserva evita repetir e en esa fila.

X usa una posición de cada hueco cerrado ordinario y la posición terminal. Así, después de ver s marcas en un prefijo, ya hay entre `s−1` y s usos de X. Las filas inferiores solo usan huecos ordinarios. Aplicá a ellas el [suavizado del lema original](../virtual-extension/RESULTADO.md), con primera fila M fija, sin tocar X. Resultan los entrelazados pedidos. La primera columna de la parte que empieza en M está activa en un prefijo de sus filas, lo que da la afirmación sobre h. ∎

## 5. Control constructivo

[tabla_b.py](tabla_b.py) realiza los pasos anteriores. Para la matriz elige las filas de mayor demanda residual, como en el [control de la tabla original](../virtual-extension/RESULTADO.md). Su verificador solo lee el orden, X y las filas inferiores. Recuenta las cargas y los tamaños, controla cada diferencia de prefijos y comprueba las apariciones de h y el uso de la posición terminal.

El recorrido exhaustivo para `3≤m≤7` considera todas las cargas de h y e, los multiconjuntos de cargas de las otras marcas y las particiones de la carga restante entre columnas sin marca. Omite columnas sin marca de carga cero. Pasaron 31.214 perfiles. Se agregaron 504 casos para tamaños seleccionados entre 8 y 50, con semilla 924. Sobre las 31.718 tablas hubo 17.525 finales independientes y 14.193 compartidos.

Se usó una columna sin marca en la reserva 2.707 veces. En los ajustes hubo 167 transferencias entre individuales, 55 intercambios de marcas, 12 intercambios de columna sin marca, 20 transferencias desde un doble con última carga restante cero y 7 desde un doble alto inicial. Se reproduce mediante la cola de trabajo con `python3 -B tabla_b.py` y límite interno de 90 segundos. El control es combinatorio. No construye los ideales de las paredes.
