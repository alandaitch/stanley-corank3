# Revisión independiente de DOS_RAYOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a [DOS_RAYOS](DOS_RAYOS.md). Revisé la prueba a mano. Cubre cualquier geometría simple de rango tres que cumpla la cota de masas (1). El primer peso es libre. No afirma el resultado para todas las asignaciones de pesos.

## 1. Ventana y asignación de testigos

Mientras el conjunto previo tiene rango tres, una contracción por un punto deja al menos dos grupos. Si hubiera uno solo, todos los puntos estarían en la recta de ese grupo con el punto borrado. Esto rige también en el último piso, aunque después solo quede rango dos.

Un corte propio $l$ del piso siguiente satisface $l\ge R_1$ y $l\le W-b-R_2$. De (3) salen $P_1\le l+b$ y $W-P_2\ge l$. Si ninguno de los cortes extremos sirve, hay cortes consecutivos a ambos lados de la ventana cerrada. Su distancia entera sería al menos $b+2$. Esto contradice el límite sobre las partes interiores. Si solo hay dos partes en el primer piso, su único corte cumple directamente las dos desigualdades.

Para justificar el orden de los testigos, si dos partes superan $b+1$, sus excesos ordenados se acotan por las dos mayores masas de testigos distintos. La cota del menor exceso vale porque ambos testigos lo alcanzan. Cuando hay menos de dos partes que superen $b+1$, las demás desigualdades extremas se obtienen con cualquier testigo de peso al menos uno.

## 2. Las dos elecciones

Aunque se haya salteado un punto pesado en algún paso, el primer punto actual $x$ del resto deja únicamente puntos posteriores en el orden inicial. Eliminar puntos solo reduce las masas de los grupos. Al quitar a $x$, los grupos distintos de $X$ mantienen su masa. Dos de ellos superiores a $b+1$ violarían (1).

Si se elige a $x$, la recta $px$ da exactamente el exceso de $X$ cuando se necesita. El punto de peso máximo $c$ del otro grupo $Y$ pertenece a una recta distinta por $x$. Esto prueba las dos cotas en la primera posibilidad.

En la segunda, la elección del primero de $Y$ hace que todo $Y$ salvo ese punto esté en el conjunto posterior correspondiente. Por (1) sobre $p,y$ se tiene $M-c\le2c+1$. Como $M\ge b+c+1$, resulta $b\le2c$. Ahora (1) sobre $p,x$ deja en cada otro grupo, sin $x$, masa a lo sumo $2b+1-M\le b-c\le c$. Así $X$ pesa a lo sumo $b+c$. En la contracción por $y$, el grupo sobre $py$ y el que lleva a $x$ son distintos. El primero mide $M-c$ y el segundo mide al menos $b$. Dan los dos testigos para el nuevo ancho $c$. Los empates de pesos no alteran el argumento.

## 3. Serie y casos numéricos

En el paso del punto $p$ de peso $a_p$, la contracción aporta la escalera de su lista multiplicada por $[a_p]$. El resto trasladado aporta la serie de la restricción multiplicada por $t^{a_p}$, o cero al perder rango. Esto también se ve separando soportes según si usan el punto. La ventana garantiza las inclusiones y las esquinas al final de cada piso conservan el grado indicado.

Para el corolario, la suma de todas las potencias positivas de $2/3$ vale dos. Con rectas de tamaño hasta tres se usan cuatro puntos a lo sumo y
$$
 \sum_{j=1}^4(20/27)^j=1061260/531441<2 .
$$
En el ejemplo final $54+36+24+16+10=140$. Tras borrar el de peso 81, el primer corte nuevo es a lo sumo 54 y el último es al menos 86. El corte anterior de 140 falla para el primero porque $54+81=135$. La orientación con corte 81 falla para el último porque $81<86$. Al elegir en cambio 54, el nuevo grupo de la recta tiene masa 86 y se conserva el grupo de 81. Esto verifica el fallo del orden fijo y su reparación.
