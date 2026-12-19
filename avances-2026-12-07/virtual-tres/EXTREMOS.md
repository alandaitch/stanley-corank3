# Tabla virtual con dos extremos prescritos

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sean m marcas entre las columnas de la [tabla de primera fila prescrita](../virtual-extension/RESULTADO.md), con `m≥2`. Dos marcas distintas deben quedar una primera y la otra última. Sean `n=m−1`, `K=⌊m/2⌋`. Las cargas cuentan usos **debajo** de la fila prescrita. Son enteras no negativas, suman `n(n+1)/2` y todas salvo las de los dos extremos son a lo sumo K.

**Lema.** Existe una tabla entrelazada con ese orden de extremos si y solo si se cumplen las siguientes condiciones.

* Las cargas extremas satisfacen `q₁,q₂≤n` y `q₁+q₂≤2n−1`.
* Hay al menos n columnas de carga positiva, contando también las extremas.

Cada extremo se usa precisamente en sus primeras `qᵢ` filas inferiores. Para el primero se mira el prefijo de una columna. Para el último se resta el prefijo de todas menos una de la suma de fila.

Las condiciones son necesarias por la cantidad de filas inferiores, la última de tamaño uno y la primera de tamaño n. El soporte importa. Con `m=8`, cargas extremas 6 y 6, cuatro columnas de carga 4 y las demás de carga cero, la suma es 28 pero la primera fila inferior requiere siete columnas distintas.

## Construcción

Usaremos los n huecos cerrados entre marcas consecutivas, la matriz de usos por hueco y el suavizado del [lema original](../virtual-extension/RESULTADO.md). Para que exista esa matriz basta que cualesquiera t huecos sumen a lo sumo `t(2n−t+1)/2`. Cada marca se asigna a un hueco que toca. Las columnas sin marca van en el interior del hueco al que se asignan. Para `m=2` hay un único hueco y la construcción es inmediata.

**Ningún extremo supera K.** Agrupá en un mismo hueco el extremo de menor carga con la menor marca interior. Cada otra marca ocupa su propio hueco, del lado que mira al grupo doble. El doble contiene una marca mínima global, así que el rango de cargas es a lo sumo K. Mandá las columnas sin marca una por una al hueco de menor carga. Se conserva el rango y aplica el lema original.

**Un solo extremo supera K.** Por reflexión ponelo al principio y reservá para él el primer hueco. El resto se trata como en [GENERAL, §2](../virtual-extension/GENERAL.md), con un cambio en el grupo doble. Formá el doble al final con el extremo restante y una marca interior mínima. El doble contiene de nuevo una mínima entre las marcas disponibles, por lo cual vale el mismo argumento de rango. Los grupos individuales regulares van a su izquierda, cada uno con su marca en el extremo izquierdo. Al hacer el ajuste de GENERAL se deja afuera el doble y se usa el orden bajo, alto para cada pareja. Así el alto puede ceder una unidad hacia la izquierda. La prueba de los cortes de flujo allí dada solo usa el rango y que el doble es único.

**Ambos extremos superan K.** Reservá para cada uno su hueco extremo sin otras cargas. Quedan `N=m−3` huecos regulares para `N+1` marcas interiores. Este caso exige `m≥5`. Agrupá las dos marcas interiores menores y dejá las demás individuales. Repartí las columnas sin marca en orden de carga decreciente, siempre al grupo de menor carga. El rango regular es a lo sumo K. El mínimo regular l es positivo. En efecto, si queda algún grupo vacío, el doble inicialmente reunía dos marcas de carga cero y cada columna positiva sin marca llenó un grupo vacío. Habría menos de N columnas positivas regulares, contra la hipótesis.

### Ajuste para bajar el rango regular a K−1

Solo hace falta si el máximo regular es `M=l+K`. Entonces `l<K`. En efecto, la suma regular es a lo sumo `n(n+1)/2−2(K+1)`, que vale `NK−2` para m par y `NK+K−2` para m impar. Con `l≥K` y un máximo `l+K` sería al menos `NK+K`.

Ningún grupo tenía inicialmente carga M. Para un individual es claro. Si las dos marcas del doble ya sumaban M, la menor pesaba al menos l y la mayor al menos `(l+K)/2>l`. Todos los individuales habrían empezado por encima de l, imposible. Cada máximo recibió por lo tanto una columna de carga K sobre carga l. Esto resulta de que en todo momento el mínimo es a lo sumo l. Como se pusieron primero las columnas de carga K y `l<K`, ese grupo empezó en l. También cada mínimo final empezó en l. En efecto, al asignarse aquella columna de carga K todos los grupos ya alcanzaban l y ninguna adición positiva anterior podía dejar un grupo en l.

Emparejá tantos máximos y mínimos como sea posible. En cada pareja hacé lo siguiente.

* Si el bajo es el doble, llamá `x≤y` a sus cargas iniciales, con `x+y=l`. El alto es individual y consta de una marca de carga l y una columna sin marca de carga K. Intercambiá la marca de carga x con la de carga l. Las nuevas cargas son `K+x` y `l+y`, estrictamente entre l y M pues `0<y≤l<K`.
* En los demás casos pasá una unidad de una marca positiva del alto al bajo. Esto deja ambas cargas estrictamente entre l y M.

El rango final es a lo sumo `K−1`. Para realizar los traspasos, poné el doble primero entre los regulares y a su derecha todos los individuales, cada uno con su marca en el extremo derecho. Cada pareja que transfiere va contigua en orden alto, bajo. Si el alto es el doble, dejá a la derecha su marca positiva elegida. Se puede ordenar así pues las parejas son disjuntas. La marca que transfiere toca ambos huecos. Una vez obtenida la matriz de usos por hueco, elegí para esa unidad cualquier fila del bajo y para los restantes usos de la marca otras filas del alto. Alcanzan porque la carga ajustada del alto es `l+K−1` y la marca tenía carga a lo sumo l. Completá cada hueco con sus columnas restantes.

### Cortes de flujo

Sean ahora l y M los extremos regulares ajustados. Una selección de t huecos que incluye k extremos recibe de ellos a lo sumo la suma de las k filas más largas, por las hipótesis sobre `q₁,q₂`. Si viola la cota, `t>k` y los `t−k` huecos regulares elegidos deben superar en promedio `(2n−t−k+1)/2`. En particular

```
2M ≥ 2n−t−k+2,
2l ≥ 2n−t−k+2−2(K−1) ≥ n−t−k+3 ≥ n−t+1.
```

Los extremos omitidos también tienen carga al menos `(n−t+1)/2`. La suma del complemento es entonces al menos `(n−t)(n−t+1)/2`, contradicción con el total.

Esto da la matriz. Cada fila usa a lo sumo una vez cada hueco y cada columna. Las asignaciones se hacen dentro de los huecos cerrados aun para las marcas partidas. Valen por lo tanto los intervalos de prefijos del lema original. El suavizado da el entrelazado sin modificar las cargas ni la fila prescrita. ∎
