# Revisión de Tres colas. Tercera lectura independiente

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

Leí [Tres colas](TRES_COLAS.md) en dos vueltas.
Escribí y ejecuté el [control](revision_tres_colas/control.py) antes de consultar el programa de desigualdades del autor.
El [registro](revision_tres_colas/control.log) distingue el control deductivo de la exploración de paridades.

## Primera vuelta

**Reducción y capacidad.**
El caso $b<4$ pide $D_4<k$, exactamente la hipótesis de Cuartetos tardíos, con sus antecedentes.
Para $b\ge4$ y fallo de Dos colas, hay dos rayos de $S$ de tamaño al menos $\chi+2$ y una recta de $Y$ de tamaño al menos $\chi+3$.
En particular $e$ se define antes de agotar $Y$.
En (3) se pierde un punto por cada posible intersección salvo las de dos rayos de $S$.
Al poner $v=i$ el lado derecho ya es negativo. Para $0<v<i$ también.
Los extremos de la cota cóncava para $k-Y_e$ dan $3e$ y $e(e+1)/2+2$.

En el conteo por umbrales, los largos que superan $k$ no se piden.
Para $x\le K-3$ basta la unión de cuatro rectas.
Para $K-2\le x\le h_{a+1}+1$, el último pedido de la tercera cola es menor que $x$ y se descuentan dos puntos por nivel en las otras colas desde $e$.
En el tramo final, con $y\ge a$, la suma es hasta $s-a+(y-a-1)^++2a+2\le K+y$.
Cuando $y<a$ basta $w+a+3\le K$.

**Pagos.**
El corte entre retiros regulares y salidas en la primera ronda adicional se sigue del descenso de al menos $2a$ frente a un intervalo de ofertas de amplitud hasta $a$.
En la segunda ronda, comprimir desde $l$ permite pagar un prefijo entero aun si la desigualdad estricta de necesidades contra filas no forma un prefijo.
Las respectivas salidas se pueden asignar en sus propias filas antes de mejorar por intercambio.
El ajuste de la torre de $p$ solo necesita acotar el exceso en el siguiente nivel.
En el enlace con la cola ese exceso es cero.

Las salidas que contribuyen a $C$ admiten la asignación en orden creciente.
Retirar antes un prefijo de filas mayores no reduce el mínimo suficiente mientras aún exista tal fila.
La compresión en la segunda ronda adicional carga huecos a reservas que en ese momento tienen hasta $l$ filas superiores.
Las filas superiores a un hueco cobrado se retiran en esa misma ronda.
Por ello no vuelven a contar en el coste posterior.
En el supuesto fallo no puede quedar una fila de largo $k$ porque $H+l<k$.
La cota del área libre cuenta los pares con reservas exactamente una vez.
En el nivel dos, después de la rebaja y de los dos pagos adicionales, todavía se puede perder hasta $1+\lfloor\sqrt{2(a-1)E/3}\rfloor$ con diferencia final al menos uno, por (12).

**Presupuestos.**
En (14) el programa recorre los 8 193 375 cuádruples indicados y obtiene mínimo uno.
En (16) recalculé las parejas entre los grupos mediante la diferencia de cuadrados de sus cardinales.
Resté el exceso permitido de las rectas elegidas y $2K$ por los demás rayos de $P$.
Con tres grupos comprobé 127 500 elecciones y con cuatro 255 000, contando repeticiones.
Se comprobó el signo antes de elevar al cuadrado.
Los mínimos de la diferencia de los cuadrados son 50 881 y 29 225.
Para reemplazar $E$ por $E_0$, la derivada de la raíz con su coeficiente es a lo sumo $4\sqrt{(J-2)/E_0}/3\le2/5$.
En la franja $J\ge256$, el mínimo de la cota de cuatro rectas se obtiene con $s=J$ y con $t,u$ en los extremos según el signo de $a-J/5$.

**Paridad y ventanas.**
El pivote permite conservar un apoyo para cada corte, incluso cuando es una unidad eliminada.
En el deslizamiento de $\nu$ la unidad anterior se recupera después de la parte.
Se pueden cambiar las marcas en ambos tramos.
En la sucesión de estados de suma par, una caída inmediata desde dos impares da libertad para elegir cuál seguirá impar.
Si se sube directamente en dos desde dos impares, se llega a dos pares.
De aquí que una transición de malo a malo sea ascendente y use al menos dos pasos.
La identidad $b'-g=d-r'$ y las $U$ subidas implican $g\ge U\ge d$.
En particular $3g+3d-2r'\ge6(d-r')$.
Con (11), el máximo entero de parejas disponible alcanza la rebaja redondeada hacia arriba.
La fusión quita cortes aislados y deja intactas las partes extremas de tamaño al menos dos.
Las paredes conservan así la igualdad para las esquinas defectuosas.

Como dato, el programa recorre por programación dinámica todas las palabras de once pasos del alfabeto reducido.
Son 362 797 056 palabras.
Hay seis letras, según se trate de bajar, mantener con cada sentido posible del traslado, subir en uno en cada lado o subir en ambos.
Para cada par de cantidades se guarda el mínimo de seis veces la pérdida menos siete veces el total de pedidos.
Se reúnen palabras con la misma tabla de mínimos.
Se comprueba la existencia de una opción con valor no positivo en cada prefijo.
La prueba para toda longitud sigue siendo la cuenta de excursiones del §8.

## Segunda vuelta

Releí la versión que explicita la retirada del prefijo inicial, la desigualdad para $y<a$, la unidad anterior al deslizar y el caso de rayo común vacío de Dos prefijos.
Contrasté los mínimos del cómputo deductivo con los del autor.
No encontré una objeción pendiente.
La conclusión es candidata asistida por cómputo, con dos pesos propios y un peso común en todos los demás puntos.
