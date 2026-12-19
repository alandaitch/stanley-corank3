# Una recta de pesos arbitrarios y un peso exterior en un sistema de Steiner

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N simple de rango tres, con sistema lineal `S(2,q+1,n)`. En una recta L y en un punto p fuera de L se admiten pesos enteros positivos arbitrarios. Los demás puntos tienen un peso común entero positivo w. Entonces el vector h del dual ponderado es una O-sucesión pura.

En particular vale para todo plano proyectivo y todo plano afín, desarguesiano o no. Usamos q para la longitud de recta menos uno. Si `q=1`, el matroide es uniforme y ya vale el [corolario PR-Unif](../../avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md). Supongamos `q≥2`.

## 1. Las dos paredes necesarias

Sea `t=(n−1)/q` el número de rectas por punto y b el número de rectas. Tenemos `n=qt+1` y `b=nt/(q+1)`. La matriz punto-recta C satisface `CCᵀ=1·1ᵀ+(t−1)I` y tiene rango n porque `t>1`. Así `b≥n` y `t≥q+1`.

Borramos L primero, por el eje z. En la contracción de cada uno de esos puntos, fuera de la clase residual de L, las masas son las mismas: una clase `a_p+(q−1)w` que reúne p y otros `q−1` puntos, y `t−2` clases de masa `qw`. Ponemos la clase residual de L primero, mientras exista, y conservamos ese mismo orden fuera de L. Bajar a la siguiente fila solo quita el peso del siguiente pivote a la primera clase. Así se conservan los testigos con su ventana. Para pegar la última fila, su pared exterior tiene la composición `(a_p+(q−1)w,(qw)^(t−2))` en el orden de cortes `x<l, y<W_w+a_p−l`, donde `W_w=w|N−(L∪{p})|`.

Sea `Q=N−(L∪{p})` y `W=|Q|=q(t−1)−1`. Trabajamos por ahora con w=1 en Q. Buscamos un ideal puro G de Q con estas dos proyecciones:

* En x,y cabe en la escalera `B_L` de la composición `(q−1,q^(t−2))`, con cortes `x<l, y<W−l`.
* En y,z cabe en la escalera `B_p` de la contracción por p, con cortes `z<l, y<W−l`. Ordenamos primero las `q+1` clases de tamaño `q−1`, que vienen de rectas por p que encuentran L, y después las `t−q−1` clases de tamaño q.

Estas inclusiones bastan para los pesos. Primero dilatamos G y las dos paredes por w. Se conservan las proyecciones y el vector h se transforma según la [dilatación uniforme](ASINTOTICO.md). Agregamos p por el eje x usando la pared `B_p` dilatada, según [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). En la proyección sobre x,y, la región de G desplazada en x por `a_p` está contenida en la pared de L, cuyo primer bloque aumentó en `a_p`. La parte `0≤x<a_p` cabe también, porque `B_p` tiene extensión en y a lo sumo `W_w−(q−1)w`, al comenzar con una clase de masa `(q−1)w`. W1 permite anteponer los pisos de L en orden inverso al de borrado. Esto preserva la pureza y cuenta las contracciones originales de esos puntos.

## 2. Una pila periódica con las dos proyecciones

Los pisos de G se numeran desde s=1 y la composición del piso s suma `W−s`. Su escalera tiene cortes `x<l, y<W−s−l`. Elegiremos una recta final de Q de longitud K y usaremos `k=W−K` pisos. El primer tramo de cada composición tiene masa `q−1`, y se divide como

```
(δ_s,q−1−δ_s),
```

omitiendo los ceros. Aquí `δ_s` es la diferencia entre s y el menor corte de `B_p` que es al menos s. Todos esos cortes existen hasta k: el penúltimo extremo de `B_p` deja una clase de masa a lo sumo K al final. Se cumple `0≤δ_s≤q−1`. Cuando δ decrece lo hace de una unidad; al reiniciar tras cero pasa a `q−2` o `q−1`. Reintroducir el corte en `q−2` se cubre con el extremo `q−1` del tramo anterior. Así estos primeros tramos tienen las ventanas de la pila. La primera parte de cada piso es al menos `δ_s`. Por eso se cumple la proyección sobre y,z: para el corte `L=s+δ_s` se tiene `z<s≤L` e `y<W−s−δ_s=W−L`.

Tras la cabeza queda masa `q(t−2)−s`. Escribí `s=t₀q+j` con `0≤j≤q−1`. Si `j=0`, queda un tramo de `t−2−t₀` bloques completos de masa q. Si `j>0`, queda un bloque completo menos y una cola única de masa `q−j`. Los bloques están en posiciones fijas, de izquierda a derecha, y desaparecen desde la derecha. Cada uno de los `t−3` bloques que aparece vive un número entero de períodos de q pisos empezando en s=1. Sus duraciones son `q,2q,…,(t−3)q`, siempre que el último piso corresponda a K=q o K=q+1. En total hay `R=binom(t−2,2)` períodos.

En cada período de un bloque, se puede poner un solo corte interior e y recorrer `q−1,q−2,…,1`. Se permite repetir una vez un valor de e. Se permite también detener el descenso en cualquier punto y fusionar el bloque en el resto del período. En un período completamente fusionado no hay cortes interiores. Al comienzo del siguiente período se reintroduce, si corresponde, el corte `q−1`, que tiene como testigo el extremo anterior de masa q. Dentro del período los cortes disminuyen en uno, se conservan o desaparecen. La cola suelta no pide cortes interiores. Cuando desaparece una cola, el borde que ocupaba deja de ser propio. Todas las ventanas valen. Siempre quedan la cabeza y una masa restante positiva, así que el ideal es puro.

En el piso uno, el corte interior de la cabeza es `q−2` si existe, y cada bloque completo se abre en `q−1` o se fusiona. Todos los cortes del piso uno coinciden con cortes de `B_L` o están una unidad antes. Esto da la proyección sobre x,y, pues las otras escaleras de G están contenidas en la primera. Solo resta fijar cuántas veces se usa cada tipo de período para realizar el conteo de partes de Q. Por [RY, Lema 0](../../avances-2026-11-29/rayos/RESULTADO.md), para `μ≥2` se pide una parte de tamaño μ por cada recta de Q de longitud mayor que μ, menos una si `K>μ`.

## 3. Caso proyectivo y caso general

Escribí `d=t−q−1`. Al borrar L y p, las rectas ajenas a L y p que encuentran L tienen q puntos. También tienen q puntos las que pasan por p y evitan L. Las q+1 que pasan por p y encuentran L tienen `q−1` puntos. Las que evitan L y p tienen `q+1` puntos. De estos cuatro grupos resultan las cantidades

```
X = b−(q+2)t+2q+1       de tamaño q+1,
Y = (q+2)t−3q−3        de tamaño q,
Z = q+1                de tamaño q−1.
```

Para `q=2` el último grupo tiene solo un punto por recta original y no cuenta en el conteo de partes de tamaño al menos dos.

**Caso `d=0`.** Aquí `X=0`, `Y=q²−1` y `W=q²−1`. Tomá K=q y `k=q(q−1)−1`. En `B_p` todos los cortes son múltiplos de `q−1`. Para `q=2`, Q son tres puntos no colineales y basta el piso `(1,1)`. Para `q≥3`, empezá con una repetición de `q−1` en cada período. La cabeza aporta `2q` partes de cada tamaño entre 2 y `q−2`, y `q−1` partes de tamaño `q−1`. Las colas aportan `q−1` de cada tamaño de 2 a `q−1`. Cada período aporta dos de cada tamaño y una adicional de tamaño 1 y `q−1`. Por tanto faltan `q−2` partes de cada `μ=2,…,q−2` y sobran `(q−2)(q−3)/2` partes de tamaño `q−1`. No hace falta ninguna parte q. Cambiá esa cantidad de repeticiones a pares complementarios `(v,q−v)` dentro de `2,…,q−2`, distribuyéndolos de modo que cada tamaño reciba `q−2` unidades. Cuando `q` es par, para el tamaño `q/2` usá `(q−2)/2` repeticiones porque cada una lo cuenta dos veces. La cantidad de períodos alcanza y el conteo queda exacto.

**Caso `d≥1`.** Se tiene `X=d(q−2)+d(dq+1)/(q+1)>0`. Tomá K=q+1 y `k=q(t−2)−2`. Para `q≥3`, la cabeza aporta `2(t−1)` partes de cada tamaño de 2 a `q−2`, y `q+2d−2` de tamaño `q−1`. Para verlo, hasta la altura `q²−1` hay ciclos de largo `q−1`, y después ciclos de largo q. Si `d=1`, se omite el último piso del tramo corto. Si `d≥2`, hay `d−1` ciclos largos contando el último incompleto, al que solo le falta el piso con `δ=0`. Las colas aportan `t−2` partes de cada tamaño de 2 a `q−1`, pues al final solo se omite la cola de tamaño uno.

Después de descontar cabeza y cola, los bloques completos deben aportar D copias de cada `μ=2,…,q−2` y `D+1` de tamaño `q−1`, con `D=b−3t+2≥0`. Un corte interior siempre aporta tamaños complementarios, de modo que apuntamos también a `D+1` del tamaño uno. Para `q≥3` esto requiere exactamente `(q−1)D/2+1=qR−X+1` pisos de bloque abiertos. Los otros `X−1` pisos de bloque quedan fusionados y aportan precisamente las partes q. Si q es par, la identidad implica que D es par.

Para `q=2` solo hay que ajustar el número de partes de tamaño dos. La identidad `2R−X+1=D/2+1` sigue valiendo, y su valor está entre cero y `2R`, porque `D≥0` y `X≥1`. Abrí esa cantidad de pisos de bloque con el corte 1, usando un prefijo de cero, uno o dos pisos en cada período de largo dos. Así se obtiene el número pedido de partes de tamaño dos. En adelante suponemos `q≥3`.

* Si `D≥2R`, recorré en cada período los `q−1` cortes decrecientes. En algunos períodos agregá una repetición, dejando los demás fusionados en su último piso. Las repeticiones deben aportar `D−2R` unidades de cada tamaño interior y `D−2R+1` de cada extremo. Emparejá tamaños complementarios como antes. La cantidad de repeticiones es `R−X+1≤R`.
* Si `D<2R` es par, usá `D/2` períodos con el descenso completo sin repetición y otro abierto solo con el corte `q−1`. Fusioná los períodos restantes.
* Si `D<2R` es impar, q es impar. Usá `(D−1)/2` períodos con el descenso completo sin repetición y otro abierto con los cortes `q−1,q−2,…,(q+1)/2`, repitiendo `q−1` una vez. Ese período aporta un ejemplar de cada tamaño, con un adicional de cada extremo. Fusioná el resto.

Todos los esquemas respetan las ventanas y el corte inicial, y dan exactamente las partes requeridas. Esto construye G y completa el pegado para todos los pesos. ∎

El control aritmético de las composiciones recorrió 111 pares con `2≤q≤14`, `q+1≤t≤q+22` y b entero. Verificó 13.231 pisos, sus dos proyecciones, las ventanas y el conteo de partes. El control incluyó las tres ramas de períodos y el caso especial de q igual a dos. No se presupuso que cada par del control correspondiera a un sistema realizado.

## Reducción para dos exteriores excepcionales

Si `p₁p₂` es disjunta de L, todas las filas de L tienen dos clases especiales distintas. Ahora `Q=N−(L∪{p₁,p₂})` tiene `W=q(t−1)−2` puntos y basta que G se proyecte en la escalera `B_L=(q−1,q^(t−3),q−1)` sobre x,y y en dos copias de `B_p=((q−1)^(q+1),q^(t−q−2),q−1)` sobre y,z y x,z. Los dos extremos de cada `B_p` pesan `q−1`. Esto permite pegar la arista de p₁p₂, de longitud `W−(q−1)`, y cubrir los dos tramos laterales de la última pared de L al agregar los pesos de p₁ y p₂ a la primera y la última clase de `B_L`. La proyección sobre x,y queda dentro de esa pared por el mismo traslado de cortes. Resta construir G con las tres proyecciones. Para `q≥4`, tomar K=q+1, dos tramos extremos de masa `q−1` y acortar la cola después del piso `q(t−3)` da los anchos requeridos. Con un solo corte por bloque completo, el conteo queda corto en un piso abierto: con `R=binom(t−3,2)`, `X=b−(q+3)t+3q+3` y `D=b−5t+8`, los tamaños complementarios previstos ocupan `(q−3)D/2+D+1−q=qR−X` pisos y hacen falta `qR−X+1`. Si `p₁p₂` encuentra L, además hay una fila excepcional: reemplaza `(a₁+(q−1)w,a₂+(q−1)w)` por `(a₁+a₂+(q−2)w,qw)`. Falta integrar esa fila con las otras paredes de L.
