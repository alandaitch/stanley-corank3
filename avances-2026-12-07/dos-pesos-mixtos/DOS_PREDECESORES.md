# Testigos entre los predecesores por peso

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Criterio

Sea $N$ simple de rango tres con pesos enteros positivos. Fijemos un orden por peso no decreciente, desempatando a voluntad una vez para todo el argumento. Escribimos $p$ para el último punto de una terna colineal y $x\le y\le z$ para sus pesos, con $z=w(p)$. Usamos $L=100C$ de [Testigo intermedio](TESTIGO_INTERMEDIO.md), en adelante TI. Se permiten rectas de cualquier tamaño.

**Teorema.** Para cada terna pedimos $Lx\le y$ o bien las dos condiciones siguientes.

- Se cumple $L^2x\le z$.
- Entre los puntos anteriores a $p$ hay al menos dos de peso $\ge Lx$, o hay al menos uno de peso en $[Lx,z/2]$.

Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. Se obtiene una pila con el último punto del orden dado al final y un bloque máximo expuesto en su palabra. En las ternas cuyo último punto es el último global basta, como segunda condición, **un** predecesor de peso al menos $Lx$, sin tope adicional.

El criterio incluye el de TI. Un testigo de peso en $[Lx,z/L]$ ya garantiza $L^2x\le z$ y pertenece a $[Lx,z/2]$. Ahora, por ejemplo, ante una terna de pesos $(1,1,L^2)$, pueden servir dos puntos anteriores al tercero que pesen también $L^2$. Se los puede agregar fuera de todas las ternas y dejar un punto aún más pesado al final. En ese sistema no hay testigo de peso $L$.

**Rectas de hasta tres puntos.** En este caso basta un predecesor cualquiera de peso $\ge Lx$ para cada terna que use $L^2x\le z$. Se obtiene una pila con el mismo último punto. Para esta versión la garantía de salida es que un bloque extremo pese al menos el mayor peso individual sin contar al punto final.

## 2. Qué se necesita de la primera posición

En la rama de intervalo vacío de [Separación por terna](SEPARACION_POR_TERNA.md), en adelante ST, se aplica [Cociente acotado](COCIENTE_ACOTADO.md), en adelante CA, a los superiores con un libre final $f$. Al pedir salida máxima se elige un primer superior $u$ para el enlace.

1. En [la rama con auxiliares](SALIDA_MAXIMA_CA.md) se conserva el primero por peso, con nuestro desempate.
2. En [la rama sin auxiliares](SALIDA_MAXIMA_NF.md) se lleva al penúltimo lugar un centro $g$ cuyo bloque final tiene masa máxima. Los demás conservan su orden. Por tanto $u$ es el primero o el segundo entre los superiores sin $f$. En este último caso el primer superior omitido $g$ satisface
$$
 w(g)\ge w(u)-K'>w(u)/2 ,
$$
donde $K'$ es la máxima masa de grupo de la base ampliada en esa aplicación. En efecto el bloque final de $g$ tiene aporte a lo sumo $K'$, alcanza al de $u$ y el umbral de CA da $w(u)>2K'$.

Para la versión de rectas de hasta tres puntos basta asegurar que salga un bloque de masa al menos el máximo peso individual $W$ sin $f$. En la segunda rama se toma como $g$ el último por peso antes de $f$, sin moverlo. Vale la prueba de Salida máxima de NF con la siguiente precisión. Las longitudes siguen ordenadas y todo bloque con zona tiene la longitud de $g$ y zona de longitud a lo sumo uno, pues $g$ es máximo en peso. No hace falta que las zonas de los demás centros midan a lo sumo la reserva de $g$. Esa reserva solo cubre el propio bloque de $g$ cuando empieza en el borde. Las demás zonas usan la cota uno en los dos sectores y en el régimen de promedios. En la última fila del régimen de promedios se aparta de nuevo $g$ al final con $\lambda=x_{m-1}$. Sigue dando suma centrada cero y las mismas cotas. Así $g$ queda expuesto y al menos pesa $W$. En los pasos por grupos de NF el último por peso está en el grupo superior. Podemos por tanto conservar el primer superior en las dos ramas.

## 3. Inducción

Usamos la prueba de TI con la versión relajada para el último punto global, incluso en los llamados recursivos. En la versión general se pide salida máxima. En la de hasta tres puntos se pide solo la salida del final de §1. Esta última basta porque toda reserva necesaria para enlazar en las dos ramas de ST, si existe, es una letra individual en una recta por dos puntos. Su peso es a lo sumo el máximo individual de las letras de la palabra de enlace. Lo mismo vale en rango menor que tres usando la palabra única cuando hay letras.

En ambas versiones, para cada terna se cumple $Lx\le z$ y $Lx\le W$, con $W$ el mayor peso sin el último global. De hecho $y$ o un predecesor de $p$ basta para lo segundo. Por tanto las dos cotas para las masas sobre rectas de TI, §2, se mantienen. Basta comprobar las hipótesis al pasar a las dos restricciones menores usadas en ST.

En cada restricción se conserva un segmento inicial del orden por peso seguido de un nuevo punto final. Las ternas contenidas en el segmento inicial conservan todos sus predecesores. El anterior último global se ha retirado. En consecuencia basta considerar una terna que termina en el **nuevo** último punto y usa $L^2x\le z$ con la condición de testigos.

- **Intervalo vacío.** El segmento inicial está formado por todos los inferiores y el nuevo último es $u$ de §2. En la versión general se pierde a lo sumo un predecesor de $u$. Si había dos testigos anteriores de peso al menos $Lx$ sobrevive al menos uno. Si se usaba el testigo de peso a lo sumo $z/2$, no puede ser el único predecesor perdido, pues ese predecesor pesaría más de $z/2$. En la otra versión no se pierde ningún predecesor.
- **Cuatro intervalos ocupados.** Trabajamos en los pesos originales de ST. El segmento inicial contiene todos los pesos menores que $W/2$. En particular está el centro del primer intervalo de [Umbral absoluto](UMBRAL_ABSOLUTO.md), de peso al menos $a_1W$. El punto adelantado de ST tiene peso $z\le W$, pues es distinto del último global. Entonces
$$
 Lx\le z/L\le W/L<a_1W .
$$
El centro conservado sirve como testigo suficiente para la condición del nuevo último. En esta rama sigue disponible la salida máxima también cuando solo se pide la más débil.

Así los dos llamados cumplen las hipótesis requeridas. Todas las demás cuentas son las de TI y ST, con la única modificación de la salida de §2 para la segunda versión. El Teorema 1 de la raíz da la conclusión. $\square$

[Primera revisión independiente](REVISION_DOS_PREDECESORES.md) y [segunda](REVISION_DOS_PREDECESORES_B.md).
