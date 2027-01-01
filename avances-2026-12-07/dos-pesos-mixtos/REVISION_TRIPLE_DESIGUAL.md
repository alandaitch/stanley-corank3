# Revisión del contacto de tres letras con paridades distintas

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Leí la nota en papel sin consultar código del autor. Verifiqué las cinco filas y el calendario de borrados, incluido el extremo con dos grupos impares de $C$. No encontré objeciones pendientes.

## 1. Cantidades y cortes

Para $k<s$ las columnas de Entrada desigual con $p=3$ ofrecen $LBY$ seguido de $S$ si corresponde. La fila con una mixta abajo admite la reflexión completa. En la fila con tres arriba y dos distinguidas hay otra mixta fuera del grupo, lo que no afecta el contacto pedido. Las parejas puras añadidas después del núcleo no lo separan.

Con $k\ge s$, los prefijos comunes y los prefijos $LS/XX$ reducen las mixtas a $t$ arriba y $t+j$ abajo. Se tiene $p'\ge j+1$, $q'\ge j$. Para $j=0$ se necesita además $p'\ge3$, dado por $p'=p$. Para $j=1$ la paridad eleva los mínimos a tres y dos. Para $j=2$ basta lo que se indica en cada fila. Las cantidades inferiores son las superiores menos una $B$ en todos los casos.

Escribo $Y_i$ para las primeras $i$ mixtas de $Y$, admitiendo $Y_0$ vacío. Estos son los finales superiores que sirven a los cortes inferiores en orden.

- $BBY$ usa $L,L$ y después $LBY_i$ para $1\le i\le t$. Los avances son $\beta,0$ y luego $\beta$.
- $XBYC$ usa $L,LB$, después $LBY_i$ para $1\le i\le t$ y finalmente $LBYS$. Los avances son $\beta-\gamma$ salvo el último, que es $\beta$.
- $XBBYX$ usa $L,LB$, luego $LBY_i$ para $1\le i\le t$, después $LBYS$ y $LBYSL$. El avance del penúltimo es $\gamma$. Los anteriores después del segundo dan $\beta$.
- $YXX$ usa $L$, después $LBY_i$ con $0\le i<t$ y al final $LBYS$. Los avances intermedios son $\beta-2\gamma$, admisibles incluso en la igualdad $\beta=2\gamma$.
- $XCYXC$ usa $L$, después $LBY_i$ con $0\le i\le t$, luego $LBYS$ y $LBYSS$. Los avances intermedios son $2(\beta-\gamma)$ y el penúltimo es $\beta-\gamma$. Se preservan los extremos del intervalo de pesos, incluido $\beta=\gamma$.

En las dos últimas filas $p'=3$ exige $p=l+1$ y $k=b-1$. La minimalidad de $k$ implica que $H$ supera $\binom b2-1$. Queda $H=\binom b2$. Por $2H+Z\le bc$ con $Z>0$ resulta $c\ge b$ y la paridad opuesta da $c\ge b+1$. De ahí $q'\ge4$, incluso cuando $t=1$. Así siempre puede usarse la última fila en el intervalo de pesos que la requiere.

El avance inicial cero de los prefijos se conserva al final de cada prefijo y el avance final del núcleo es $\beta$. En una pareja pura añadida al final, la primera letra inferior alcanza el comienzo de la pareja superior con diferencia $\beta$ menos el peso de esa letra. La segunda alcanza el final con diferencia $\beta$. No hace falta abrir ninguna pareja superior para la comprobación.

## 2. Borrados y cupos

La minimalidad de $k>0$ da $1\le u\le b-k$. Los índices $r$ con $r\ge b-u$ tienen $h_r=k$. Al salir de ese tramo se baja a $k-1$. Puede quedar una meseta con letras $B$ exteriores. En las bajadas siguientes todas las $B$ están en mixtas. En particular el procedimiento no requiere una segunda elección especial mientras queden $B$ sueltas.

Para las cuatro primeras filas, al borrar una $B$ exterior se puede elegir la única suelta, o bien abrir una pareja que deja una suelta. La primera bajada toma la última mixta. En $XBYC$ la $C$ liberada toca la suelta final, incluso si aún no se eliminó la $B$ intercalada. En los otros tres casos las $C$ exteriores estaban repartidas en parejas y la liberada puede quedar suelta. Al agotarse las $B$ exteriores solo quedan mixtas seguidas por una cola de $C$. De aquí en adelante borrar en la última mixta conserva todas las capacidades por adyacencia.

Para $XCYXC$ se tiene $k=b-1$ y $h_r=r$. No hay $B$ exteriores y la cola añadida solo tiene $C$ en número par. Se pierden exactamente una pareja posible al inicio y ninguna después. Borrar la $B$ anterior a la $C$ intercalada deja dos $C$ juntas y una cola impar. Borrar la $B$ de la mixta posterior a $Y$ vuelve par esa cola. Mientras quede un bloque separador de mixtas se pueden retirar primero las que tocan el grupo interior, manteniendo par la cola final. Al agotarse ese bloque, los dos grupos se unen. El argumento incluye $t=1$ y el caso sin prefijo.

Para $c$ par la capacidad normal es $bc/2-\sum_r\lceil h_r/2\rceil\ge bc/2-H$. Como $Z>0$, la desigualdad $2(H+V)+Z\le bc$ da al menos $V+1$ por integridad. Para $c$ impar, $b$ es par y $b\ge4$ por $k\ge s+2$. Hay $b-1$ índices positivos, así que $\sum_r\lfloor h_r/2\rfloor\le H-b+1$. Se obtiene al menos $bc/2-H+b/2-1\ge V+1$. Ambas cotas soportan la pérdida inicial. Las parejas $BB$ no pierden oportunidades.

El orden maestro permite abrir o cerrar las parejas puras disponibles sin imponer relaciones entre elecciones consecutivas. Tras los borrados, el piso monocromo de unos y doses sigue admitiendo el pegado de la base citado en el texto. El resultado es el lema de entrada para el contacto simultáneo.
