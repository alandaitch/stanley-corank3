# Una condición de pesos por secante

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Tenemos $r$ marcas de pesos enteros positivos propios $a_v$, de masa total $A$, y $n$ ordinarios de un peso entero positivo común $w$. El conjunto $T$ de las marcas tiene rango tres. Una secante contiene al menos dos marcas y al menos un ordinario. Escribimos $S$ para la suma de las cantidades de ordinarios de las secantes, con repetición, y $K$ para el máximo número de ordinarios en cualquier recta.

**Teorema.** Fijemos $r$. En una sucesión con $n\to\infty$, supongamos $K=o(n)$ y $SK=o(n)$. Para cada secante con conjunto de marcas $C$ pedimos
$$
 \sum_{v\in C} a_v-\max_{v\in C}a_v\le w. \tag{1}
$$
Suponemos que el dual de la expansión de $T$ tiene un ideal puro con la serie pedida cuya proyección en dos ejes cabe en la escalera de **algún** orden de los pesos de $T$. Entonces vale Stanley para el dual de la expansión de $N$ desde cierto índice. La prueba es a mano.

Para cuatro marcas de rango tres la proyección existe por [EXTENSION_CENTROS, §3](EXTENSION_CENTROS.md). Para marcas colineales sirve [CENTROS_FIJOS](CENTROS_FIJOS.md) sin restricciones de pesos. Si cada secante tiene dos marcas, (1) solo prohíbe que las dos pesen más que $w$. Puede haber muchas marcas de peso mayor que $w$ si ninguna secante contiene dos de ellas. Se permiten ordinarios en varias secantes.

La cota $S\le\binom r2 K$ muestra que $K=o(\sqrt n)$ basta para las dos condiciones geométricas. El criterio de pesos mejora el de [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md), que abre los grupos usando $A-\max a_v\le w$ en conjunto.

## 2. Una prueba de la ventana por partes grandes

Mantenemos el balance de MARCAS_LIVIANAS, §2. En cada piso de espesor $w$ ponemos las marcas y sus incrementos, las partes ordinarias prescritas y unidades de ancho $w$. La masa disminuye en $w$ al siguiente piso.

Si una parte vieja empieza en $b$ y mide $h>w$, no puede haber un corte nuevo en
$$
 (b,b+h-w). \tag{2}
$$
Esto también basta, si se cumple para cada una de esas partes. En efecto, un corte propio nuevo $l$ sin testigo viejo en $[l,l+w]$ dejaría la ventana estrictamente dentro de una parte vieja. La ventana no toca los extremos globales. En particular basta que una parte nueva cubra desde $b$ hasta $b+h-w$. Una parte que conserva su ancho y desplaza su inicio entre cero y $w$ a la izquierda cumple la condición.

## 3. Preparar las marcas

Llamamos pesadas a las marcas de peso mayor que $w$. Las demás son livianas. El orden final $\pi$ será el de la hipótesis de proyección. La continuación de [MARCAS_LIVIANAS, §5](MARCAS_LIVIANAS.md) empieza con las torres en ese orden. Para cada marca $v$ su incremento inicial es $h_v w$, con $h_v$ el máximo de $g-1$ entre los grupos de $g$ ordinarios de las rectas con esa sola marca. Se toma cero para el máximo vacío. Quitar ceros de una lista no cambia ese dato mientras todavía queden ceros. Eso se verificará en §4.

Reservamos al comienzo de cada piso del prefijo una zona de masa constante $A+Lw$. Elegimos, por ejemplo,
$$
 L=(2r+2)K+2S+3r .
$$
En ella solo se usarán partes de marcas y unidades. Describimos primero la última disposición de la zona y después todas las anteriores. El resto del piso se llenará en §4.

### Salida hacia las torres

La disposición final lleva las marcas en el orden $\pi$, con $h_v$ unidades inmediatamente después de cada una y el resto de las unidades al final. En el piso de entrada de la continuación basta fusionar cada marca con sus $h_v$ unidades. No se pide ningún corte nuevo dentro de ese tramo. Esta disposición puede repetirse mientras haga falta.

Para encontrar una disposición anterior, sacamos de la lista cada marca liviana, una por una, y ponemos en su lugar una unidad. La marca extraída va a una lista de livianas al final de las pesadas y sus reservas. Por cada sustitución gastamos una unidad del sobrante final. Leído en el sentido de construcción de la pila, este paso coloca una liviana de peso $c$ en vez de una unidad y recupera la unidad al final. Las pesadas posteriores a esa posición se desplazan a la izquierda en $w-c$. Las anteriores no se mueven. Por (2) se puede hacer el paso. El orden entre livianas de la lista final es libre pues ninguna mide más que $w$.

Llegamos así, mirando hacia atrás, a una disposición con las pesadas en su orden relativo de $\pi$ y algunas unidades antes, entre ellas y después. Al final están todas las livianas. Solo se necesitan $\sum h_v+r$ unidades como máximo antes de esa lista.

### Reservas para las secantes

Por (1) cada secante contiene a lo sumo una pesada. Para cada secante con una pesada $v$ y $g$ ordinarios, añadimos **antes de iniciar el recorrido** otras $g$ unidades a la reserva situada inmediatamente después de $v$. En total hacen falta a lo sumo $S$ unidades adicionales. Quedan al final al menos $K$ unidades de sobra. Empezamos con esta disposición de marcas individuales. Pasamos por las secantes en cualquier orden, con un piso de marcas individuales después de cada una.

- **Una pesada.** Sea $c$ la suma de las livianas de la secante, con $0<c\le w$. Las sacamos de su lista final. Sustituimos la pesada de peso $a_v$ y las $g$ unidades reservadas por la parte única de ancho $a_v+c+(g-1)w$. Agregamos una unidad al sobrante final. Así la zona conserva su masa. El comienzo de $v$ no se mueve y las pesadas posteriores se desplazan $w-c$ a la izquierda. Disminuimos ese ancho en $w$ por paso hasta llegar a $a_v+c$, enviando cada unidad liberada al final. En cada paso las pesadas posteriores se desplazan $w$ a la izquierda. La parte activa empieza siempre en el mismo lugar. Después la sustituimos por $a_v$ y devolvemos las livianas a su lista final. El acortamiento final es $c\le w$. Los desplazamientos posteriores son de $c$ a la izquierda. Son exactamente los $g$ pisos pedidos y todas las transiciones cumplen (2).
- **Ninguna pesada.** En la zona final ponemos primero, entre las livianas, la parte que reúne a las de la secante con $g-1$ unidades del sobrante. Después van las otras livianas y las unidades restantes. Acortamos la parte de una unidad por paso hasta que solo queden los pesos propios. La abrimos poniendo primero una marca de la secante de peso máximo. Por (1) esta marca cubre lo necesario de (2). Las pesadas se mantuvieron siempre en su lugar.

Al terminar se han consumido todas las reservas adicionales situadas junto a pesadas. Podemos realizar en orden inverso las sustituciones de la salida hacia las torres. Nada requiere un orden global de los ordinarios.

## 4. Coste y continuación

Si no hay secantes usamos directamente el lema de continuación con prefijo vacío. Supongamos $S>0$. El recorrido inicial, hasta alcanzar la disposición final, usa $T_0=S+O_r(1)$ pisos. Tenemos
$$
 K T_0=o(n),\qquad T_0=o(\sqrt n),\qquad L=O_r(K).
$$
En efecto, $S=O_r(K)$ y $S^2=O_r(SK)$. En el piso absoluto $s$ queda a la derecha de la zona fija una masa de $(n-s-L)w$.

Sea $e$ el número de rectas que no contienen marcas. Podemos pasar a subsucesiones como en MARCAS_LIVIANAS. Si $nT_0=o(e)$, completamos por unidades y terminamos el prefijo con $t=T_0$. Se gastan $o(e)$ unidades. Esto incluye $e=\Theta(n^2)$.

Si $e=O(nT_0)$ usamos §4 de la misma nota. Detallamos la aplicación para incluir el coste de nuestra zona. Ponemos $x=\sqrt e$ y elegimos enteros $h,D$ con
$$
 \sqrt{T_0}=o(h),\qquad h=o(D),\qquad D=o(n/x)
$$
y $D$ potencia de dos. Es posible pues $T_0^2=o(n)$ y $e=O(nT_0)$. Tenemos $K=O(x)$, $e\ge(1-o(1))n$, $D=o(x)$ y $D^2=o(n)$ por los mismos recuentos de incidencias.

Durante los primeros $T_0$ pisos usamos un tramo fijo de ancho $n-T_0-L$ en unidades al salir de la zona reservada. Repetimos los tamaños de uno a $h$, truncando el último. Al final de cada piso completamos en unidades. Se gastan $O(nT_0/h^2)=o(n)$ partes de cada tamaño en el tramo fijo. En las dos zonas de unidades se gastan $O(LT_0+T_0^2)=o(n)$ en total. Los cortes en la frontera se conservan porque la masa inicial es fija.

Mantenemos la disposición final en la zona reservada y aplicamos al tramo fijo la alineación y la división por mitades de [PREFIJO_TRIANGULO, §§4.4 y 4.5](PREFIJO_TRIANGULO.md). Empezamos con masa $n-T_0-L\sim n$. En $O(D)$ pisos extra se llega a partes de ancho a lo sumo dos. El gasto adicional de la zona inicial es $O(LD)=o(n)$. Como allí, se usan en total a lo sumo $3n/4+o(n)$ unidades y a lo sumo $5n/8+o(n)$ partes de cada tamaño mayor. La demanda disponible en cada tamaño usado es al menos $(1-o(1))n$, y esos tamaños son $o(x)$. Las cotas de margen y de tamaños de MARCAS_LIVIANAS, (4), se cumplen.

En ambos casos $t=o(n/K)$. En cada marca se consumieron $t-S_v$ ceros, donde $S_v$ cuenta los ordinarios en secantes de la marca. Hay al menos $(n-S_v)/K$ ceros disponibles antes del consumo. Por tanto quedan ceros. El lema de continuación da las frecuencias restantes y el orden $\pi$. Sus cortes iniciales dentro de las torres se apoyan por la disposición final. Los posteriores tienen la forma $A+jw$ y se apoyan porque después de las marcas y sus unidades previstas solo quedaron unidades y parejas. La pieza de $T$ se pega en el último piso por hipótesis. El balance y la pureza de MARCAS_LIVIANAS, §2, concluyen. $\square$

## 5. Intento que falla

Reservar solo $g-1$ unidades después de la pesada puede desplazar las pesadas posteriores **hacia la derecha** en $c$. Si la primera pesada posterior mide más que $w+c$, su nuevo inicio cae dentro de (2) y es un corte prohibido. Reservar $g$ paga el redondeo y hace que el desplazamiento sea hacia la izquierda. Si $c>w$ el paso de apertura usado aquí deja una ventana sin testigo. Esto limita la construcción.

[Revisión independiente](REVISION_SECANTES_LOCALES.md).
