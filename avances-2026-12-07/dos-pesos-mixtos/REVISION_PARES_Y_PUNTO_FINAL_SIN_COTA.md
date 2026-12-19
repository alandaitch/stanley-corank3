# Revisión de la entrada sin cota para las ternas BBC

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen.** Favorable para [Pares y punto final sin cota](PARES_Y_PUNTO_FINAL_SIN_COTA.md) con las hipótesis que mantiene de [Pares y punto final](PARES_Y_PUNTO_FINAL.md). Verifiqué los cambios del argumento y su compatibilidad con el resto de la prueba. No leí programas del autor.

## Ronda 1. Ventanas inferiores y clasificación

Para $k>s$, se tiene $b-s\ge 2t+\delta+1$ y $c-s\ge 2t+\delta$. Como ambos lados izquierdos son pares, $l\ge t+1=u+\lambda$ y $z\ge t+\delta=u$. Para $k=s$ se usa la nota anterior. Si $s=b$ o $s=c$ no se entra en el caso nuevo.

En $LS/XX$ sin ventaja inicial, el avance interno es $2\beta-(\beta+\gamma)=\beta-\gamma$. En $SL/XX$ con ventaja inicial $\beta$, es $\beta+2\gamma-(\beta+\gamma)=\gamma$. El especial $LS/XC$ o $SL/CX$ tiene el avance interno respectivo $\beta-\gamma$ o $\gamma$ y el final $\beta$. En $L/B$ el avance final también es $\beta$. La cuenta inferior es $s+2t+\delta=k$. Los grupos copiados mantienen todas las oportunidades puras requeridas. Para $\delta=1$ la única $C$ suelta toca una $X$, incluso si antes o después hay grupos $Y$. Para $\delta=0$ solo sobra una $B$. Se conservan las hipótesis del borrado.

Reconstruí la clasificación a partir de los dos emparejamientos. Una arista azul sola entre $B,C$ da $SL$ al ordenar $C$ antes de $B$. Una azul sola que toca a $A$ deja solo el otro grupo. Dos aristas dejan $Y$ cuando la roja es $BC$, y en otro caso dan $LS$ o $SL$. En el camino de dos rojas, las rojas $AB,AC$ dan $SL$ y una roja $BC$ va primero, dando $YL$ o $YS$. En el camino de dos azules las tres opciones dan respectivamente $Y$, $LSL$ y $SLS$. Para $SLS$ se lee la disposición anterior al movimiento que separa el permanente. Los empates permiten mantener el orden de pesos usado en esta clasificación. No pueden coexistir $YL$ e $YS$, ya que exigirían que después de cancelar aristas comunes quedaran tanto roja como azul de tipo $AB$.

## Ronda 2. Parejas opuestas, grupos sobrantes y extremos

Una componente con una $L$ sobrante y otra con una $S$ sobrante producen tantas parejas consecutivas como el número total de $L$. Se ve concatenando $L$ o $LSL$ con $S$ o $SLS$. El prefijo $Y$ de $YL$ se deja al principio. Si en cambio hay $YS$, se comienza por ella y se obtienen parejas $SL$ con la otra componente. Los dos prefijos nunca se necesitan a la vez. Cada desequilibrada no emparejada aporta todos los grupos del color que tiene en menor cantidad. Se alcanza por tanto $\min(l',z')$.

Con $\delta=1$ se puede marcar la última pareja positiva seleccionada o la primera negativa cuando no haya positiva. Con $\delta=0$ hace falta además una $L$ de transición. Si sobra una $L$ en $LSL$ se utiliza la última dejando $LS$ antes, o la primera dejando $SL$ después. Una sobrante en $YL$ se puede colocar con su $Y$ sin consumir otra pareja. Si no sobra, al anular la última pareja positiva o la primera negativa se conserva $l'-1\ge u$. Los demás grupos que no se eligen se copian cualquiera sea su posición respecto de la transición.

Verifiqué aparte los dos extremos posibles cuando la componente de $g$ no se puede reservar sin usarla.

- Si aporta $S$ y $z=u$, una de las componentes con excedente de $L$ se puede poner delante de esa $S$. Las concatenaciones son $LS,YLS,LSLS$. Después del reflejo de lo restante hay al menos $\lambda$ sobrantes de $L$ disponibles. En particular $LY$ puede ponerse en la frontera y $LSL$ puede iniciar la zona negativa usando su primera $L$.
- Si aporta $L$, $l=u+\lambda$ y $z\ge l$, las concatenaciones finales posibles son $SL,YSL,SLSL$. Con $\delta=0$ la primera pareja negativa puede entregar su $L$ incluso si es parte de $SLSL$, pues las siguientes permanecen a su derecha. Con $\delta=1$ se conserva todo el paquete.

Las demás componentes de $g$ aportan solo $Y$ o nada. Para $a$ impar no se requiere un vértice reservado, pues $g$ se añade suelta.

## Ronda 3. Excepción pequeña

La rama restante obliga a $z=t$, $l=t+1$, $k=c$ y $b=c+2$. El mínimo de $k$ da $(c-1)(c+4)<c(c+2)$ y por tanto $c<4$. Como $c$ es positivo y par resulta $c=2$, $b=4$, $s=0$, $H=4$. Las cuatro ternas $BBC$ consumen los ocho pares de clases inferiores. Así no hay $V_{BC}$ ni aristas rojas de $BC$.

Si la $S$ y la otra $L$ quedan forzadas como $SL$, no es una arista azul de $BC$ ni un camino de tres aristas, que también necesitaría $BC$. Para dos aristas, la roja $AC$ con azul $AB$ daría $LS$. Queda la roja $AB$ con azul $AC$. La $L$ correspondiente es de un permanente y se abre sin perder capacidad pura. En $SBBL/BXX$ el primer corte inferior usa $S$ con avance $2\gamma-\beta$ si es no negativo, y en otro caso $SB$ con avance $2\gamma<\beta$. El siguiente usa $SBB$ con avance $\gamma$. Los cortes inicial y final tienen avances cero y $\beta$. Este caso también funciona en la frontera $2\gamma=\beta$.

## Ronda 4. Reflejos y préstamo

En una componente de igual masa antes y después, la reflexión convierte un avance $e$ en $-e$. Tras la componente distinguida la diferencia de masas acumulada es $\alpha$ y el avance global queda en $[0,\alpha]$. En una transición con inserción dentro de la propia componente la reflexión da directamente $\alpha-e$. Las componentes que conservan el orden de letras y solo cambian los cierres usan la regla del orden maestro. El empalme inferior se comprueba con los signos de los paquetes ya reflejados.

Cuando todos los permanentes están separados y hay préstamo, cada uno ocupa una componente $SLS$ y hay al menos dos. La llegada de capacidad uno está en la componente de $g$ si $h-2F=1$. En ese caso puede prestarse cualquier $SLS$ situada antes sin reflejar o después reflejada. Si llega en otro permanente, el primero no reflejado tiene a todos los demás después. Si todos se reflejan, el último tiene a todos los demás antes. La capacidad uno es la segunda llegada del permanente que la recibe y no genera un segundo movimiento de separación simultáneo. El argumento vale en particular para $2\gamma>\alpha$, donde el cambio de la última fila requiere de verdad controlar el lado de esa llegada. No se consume una oportunidad pura contada.

Como contraste adicional verifiqué por búsqueda independiente 781 casos de concatenación abstracta con hasta cuatro componentes distintas de la reservada, hasta doce letras inferiores y sin la rama excepcional de la ronda 3. Permití la posición al final para $L$, y al final o tras una componente para $S$, con los reflejos correspondientes. En todos los casos cupieron las parejas y el grupo especial. Esta comprobación finita complementa la revisión a mano y no se usa como prueba.
