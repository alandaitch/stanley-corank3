# Revisión de Dos marcas con la clase liviana impar y de mayor tamaño

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable sobre [Desfase C mayor](DESFASE_C_MAYOR.md). Leí la nota y las referencias matemáticas sin usar programas ni registros del autor. El [verificador independiente](rev_desfase_c_mayor.py) se ejecuta con Python 3 sin argumentos. El [registro](rev_desfase_c_mayor.log) contiene 199 comparaciones locales, incluidos los extremos, con todas las puras abiertas en la fila de origen y cerradas en la de destino. Cada renglón indica la sección, el paso, las ventajas inicial y final en longitud y número de $B$ y, para cada corte de partida en orden, el índice del corte de llegada empezando por cero. Repetí también los inventarios.

### Hipótesis y entrada

Los tamaños son positivos. El caso de una sola marca o de ninguna está cubierto por las referencias de Dos marcas. Al haber dos, cada extremo de una arista dispone de su letra libre por unicidad de la recta que contiene dos puntos. En los aislados la paridad garantiza al menos una letra libre. Esto justifica los dos grupos sin un grupo intermedio de aislados saturados. La cola retira un número par de $C$ y la parte activa conserva una $C$ de exceso. Aun reservando una $C$ se pueden usar hasta $2n$ mixtas y al reservar una $B$ hasta $2n-1$. Las puras de la cola, situadas fuera de las listas de centros, se pueden abrir sin afectar las ventanas. El corte interior de un $S$ cerrado se sirve por el principio de la pareja, con avance igual a la ventana menos $\gamma$.

El parámetro $k$ se calcula con los tamaños originales. Que $k\le 2n-1$ es inmediato porque $\#BBC\le \binom b2$ y el valor $b-1$ alcanza esa cota. No se precisa una mixta superior. Verifiqué por separado la entrada $k=0$, incluso con todas las mixtas superiores nulas, y $k=1$. En las entradas largas $h\ge1$ y $u\le h-1$ para ambas paridades, incluso con $k=2n-1$. Los primeros $v$ ordinarios son $LS$ o $XX$ arriba, porque el cambio es posterior o todos los primeros $T$ ya se activaron en la primera fila. La ventaja es cero para $j=2$ y $(1,0)$ para $j=3$. El especial en la posición $v+1$ deja $(1,1)$ en ambos casos. Si $u>v$ los ordinarios extra de abajo con $XX$ encuentran $SL$ arriba. Las demás posiciones admiten la regla corta. En total se pierden exactamente una $B$ y ninguna $C$ respecto de la parte activa superior. Para $k>0$ par se mantiene la $C$ suelta al lado de una $X$ en $XXC$ y la única $B$ suelta está en el especial. Para $k$ impar no hay sueltas. Con la cola se cumplen las hipótesis de descenso de Exteriores con pesos propios, §5.

### Comparaciones dentro de cada grupo

En el primer grupo $t=\max(0,\lfloor(s-1)/2\rfloor)$ crece débilmente incluso en $0,1,2$. La oscilación de $i$ entre 1 y 2 es inocua porque cada dirección acepta los dos signos. El salto de 0 a 2 y su inverso siempre concuerdan con el sentido de variación de $s$. En el máximo par positivo coinciden las dos listas. En el máximo impar $CXCB$ acepta el signo negativo al entrar y al salir desde o hacia todas las opciones indicadas. Esto también sirve si hay varios máximos o si la fila escogida es primera o última. El caso constante cero mantiene $CLS$ y ordinarios $SL$.

En el segundo grupo la reserva está a la derecha y se invierten los signos. Cuando $a\le d$, los dos estados del terminal izquierdo se comunican en ambos sentidos con ambos signos. Los cambios a $XXB$ y desde él tienen los signos de un ordinario con reserva final. Cuando $a>d$, el índice $j$ alterna entre 0 y 1 antes de llegar a 2, y $j\ge2$ equivale a $t'=h$. Los estados 2 y 3 son comunes a las dos listas y el signo para pasar entre ellos depende de la fase. Los $h-1$ ordinarios están entonces todos activos. En las dos ramas conté las puras de los terminales juntos, retirando la $B$ reservada. Los ordinarios no alteran la paridad del resto. Las reservas y los signos obligados en los cambios de estrella cumplen las reglas de Estrellas, §§2 y 3, pues al entrar a la primera hoja se inserta la raíz por el lado de su marca y en las hojas siguientes las inserciones del mismo lado se hacen por fuera de esa raíz.

### Enlace entre los grupos

Con $n=1$ vale el signo negativo desde $CLS$ y el positivo desde cualquiera de las otras cuatro salidas, para ambos destinos. Con $n=2$ el medio es vacío y el enlace compara directamente los dos extremos. En general, para $a\le d$ el signo es negativo y, tras el primer terminal, se lleva $(-1,-1)$. En las $h-1$ posiciones centrales hay $\min(a,h-1)\le\min(d,h-1)$ activas y todas las inactivas son $SL$ a ambos lados. El último ordinario antiguo solo puede ser $XX$ cuando $a=d=h$, caso en que llega a $XXB$. Desde $SL$ se alcanzan ambos destinos. Se recupera el desfase.

Para $a>d$ el máximo del primer grupo es positivo. El primer terminal nuevo tiene índice a lo sumo 1 ya que $d<h$. El signo es positivo y se gana $(1,1)$ al salir de ese terminal. En las posiciones centrales solo se pierde actividad, pues $\min(a,h-1)\ge d$. El último ordinario, sea $SL$ o $XX$, compensa el desfase al llegar a $SB$. En ambos enlaces el signo global es libre porque no cruza ninguna arista entre los dos grupos. Estos pasos no precisan modificar filas ya construidas.

No encontré errores ni restricciones suplementarias.
