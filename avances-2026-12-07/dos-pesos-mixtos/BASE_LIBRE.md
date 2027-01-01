# Rectas de tres puntos y base libre en los pesos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado a mano

Usamos el orden de inserción $p_0,\ldots,p_{n-1}$ y la notación de [Régimen lexicográfico](REGIMEN_LEXICOGRAFICO.md), en adelante L. Suponemos pesos positivos. Identificamos los puntos con sus índices. La letra máxima es la de mayor índice, aun en los empates. El último peso es libre. Para $X\subseteq\{0,\ldots,n-2\}$ escribimos $a(X)=\sum_{i\in X}a_i$.

Pedimos que las sumas de un mismo número de pesos respeten, con empates, el orden de L. Es decir,

$$
 |X|=|Y|,\quad X\ne Y,\quad \max(X\triangle Y)\in X
 \quad\Longrightarrow\quad a(X)\ge a(Y). \tag{1}
$$

En particular, los pesos salvo el último son no decrecientes. Para comprobar (1) alcanza con pedir, para cada $i\le n-2$ y $1\le j\le i$,

$$
 a_i+\sum_{v=0}^{j-2}a_v\ \ge\ \sum_{v=i-j}^{i-1}a_v. \tag{2}
$$

En efecto, (1) implica (2) al comparar esos dos conjuntos, aunque se solapen. A la vuelta, $j=1$ da la monotonía. Cancelamos la intersección en (1). Para $i$ máximo de la diferencia y $j$ tamaño de cada resto, (2) compara el mínimo de la izquierda con el máximo de la derecha.

**Test central.** Alcanza una comparación por cada $i\ge1$, la de $j=\lceil i/2\rceil$. Suponemos por inducción que los pesos anteriores están ordenados. Al despejar $a_i$ en (2), la cota inferior cambia en $a_{i-j-1}-a_{j-1}$ al pasar de $j$ a $j+1$. Por ello llega a su máximo en el índice indicado. En particular, la cota incluye $j=1$ y mantiene el orden. El revisor propuso esta simplificación.

**Teorema.** Si cada recta tiene a lo sumo tres puntos y vale (1), hay una pila anidada con ese orden. Para los pesos enteros positivos de las clases paralelas de un matroide de rango tres sin lazos, el vector $h$ de su dual es una O-sucesión pura.

**Corolario.** Para todo $W$ tal que los pesos sean positivos, sirven $a_i=W+e_i$ con $e_i\ge0$ y $e_i\ge\sum_{v<i}e_v$ para $i\le n-2$. En (1) se cancela $W$ y basta el desvío de la última letra de la diferencia. Si (1) vale sobre todos los puntos, cualquiera de ellos puede ir al final, con los demás en su orden relativo. Basta restringir (1).

Por ejemplo, la lista de pesos de las letras $(1,2,3,4,6)$, aparte del último peso libre, cumple (1). No puede escribirse con los desvíos del corolario. Haría falta $W\le 1$ y $6-W\ge 10-4W$. La condición (1) también admite $(1,2,3,4,6,10)$.

Esto responde al intento 5 del [relevo del 18](CONTINUAR_18.md). [T3, §5.4](../../avances-2026-11-29/t3/RESULTADO.md) dio el régimen y la regla de protección. L, §§4–6, trató las ternas de tres centros seguidos. Conservamos esa inducción. Quitamos la cota inferior sobre $W$ y admitimos empates. El [Teorema 3 de la raíz](../../RESULTADO.md) admite rectas de cualquier tamaño bajo otra condición de crecimiento. Aquí se mantiene el límite de tres puntos por recta. No hay prueba general.

## 2. Control de una transición

Sea $B$ la disposición vieja. La nueva $A$ agrega la letra máxima $g$. Hay que servir cada corte viejo $a(P)$, con $P$ prefijo de bloques de $B$, por un corte nuevo en $[a(P),a(P)+a_g]$. Solo miramos prefijos propios no vacíos. Por [Tres parejas, §2](TRES_PAREJAS.md), una falla equivale a que un bloque $Q$ de $A$, precedido por el conjunto $D$, cumpla

$$
 a(D)<a(P),\qquad a(D\cup Q)>a(P)+a_g. \tag{3}
$$

En efecto, la ventana queda estrictamente entre dos cortes sucesivos. Se requiere $a(Q)>a_g$, luego $Q$ es pareja. Invertir ambas disposiciones conserva la compatibilidad por complementos.

En las aplicaciones, tras invertir si hace falta, no habrá parejas después del bloque de $g$. Si ese bloque es pareja, irá al final. Para una pareja $Q$ sin $g$, sea $d=|D|$. Si $|P|\ge d+1$, tomamos $d+1$ letras de $P$ y agregamos $g$. Por (1) su masa es al menos $a(D\cup Q)$. Queda descartada (3).

**Regla.** Para cada pareja sin $g$ de masa mayor que $a_g$ basta probar $a(P)\le a(D)$ cuando $|P|\le d$. Para la pareja final con $g$ basta probar lo mismo para todo prefijo propio. Usaremos que si $|P|\le d$ y $\max(D\triangle P)\in D$, entonces $a(P)\le a(D)$. En efecto, se puede completar $P$ hasta $d$ con letras de $D\setminus P$, dejando fuera esa máxima salvo que se llegue al propio $D$.

**Protección.** Si la mayor letra vieja $r$ está en el último bloque de $B$ y no está emparejada con $g$ en $A$, ponemos primero el bloque de $r$ y último el de $g$. Todo orden del medio sirve. Para el primer bloque $D$ es vacío. En los demás, $D$ contiene a $r$ y el prefijo propio $P$ no. Para la pareja final $|D|=|B|-1$ si $|B|$ cuenta letras. Se aplica la regla. Es la construcción de T3 y L con la hipótesis (1).

## 3. Dos pasos cuando tres centros seguidos forman una recta

Sean $L_0$ las $n_0\ge1$ letras viejas, $r$ la máxima y $t,g$ las dos que se agregan, en ese orden. La disposición inicial $V^-$ termina en el bloque de $r$. Las parejas en el primer paso forman un emparejamiento parcial $M$ de $L_0$, con $t$ suelta. En el segundo son un emparejamiento parcial $N$ de $L_0$ más $[t\,g]$. Buscamos $V,V'$ con ambas transiciones compatibles y $[t\,g]$ en una punta.

**Si $a_g\ge2a_r$.** Ponemos en $V$ primero el bloque de $r$ y al final $t$. Vale la protección. En $V'$ ponemos los bloques de $N$ con sus sueltas en cualquier orden y al final $[t\,g]$. Las parejas anteriores pesan a lo sumo $2a_r$. Todo prefijo propio de $V$ está en $L_0$, que precede a la pareja final. Esto termina el caso.

**Si $a_g<2a_r$ y $r$ tiene pareja $[r\,u]$ en $M$.** Usamos el caso C de L, §5. Sean $b$ la cantidad de parejas de $M$, $s=n_0-2b$ y $\lambda_1,\ldots,\lambda_s$ las sueltas de $L_0$ en $M$. Tomamos

$$
 V=[r\,u]\ P_2\cdots P_b\ t\ \lambda_1\cdots\lambda_s,
$$

con las demás parejas $P_i$ de $M$ en cualquier orden. En el primer paso la regla de §2 vale para las parejas anteriores a $t$ por el mismo argumento de protección. No hay parejas después. En particular, **para este paso** la prueba de §2 solo necesita que la letra nueva no preceda a ninguna pareja.

En $N$ separamos el bloque de $r$. Del resto tomamos $b-1$ unidades de dos letras, cada una una pareja o dos sueltas seguidas. Alcanza porque quedan al menos $n_0-2\ge 2b-2$ letras y cada pareja se puede usar entera. Llamamos $F$ a los bloques restantes. Ponemos

$$
 V'=[t\,g]\ E_1\cdots E_{b-1}\ F\ (\text{bloque de }r).
$$

Para la segunda transición invertimos $V,V'$. Todo prefijo propio $P$ de la vieja invertida omite $r,u$. En la nueva invertida, el bloque de $r$ es el primero. Para cualquier pareja posterior salvo $[t\,g]$, el conjunto $D$ contiene a $r$.

- En $F$, $d\le s$ porque después de $F$ quedan $2b$ letras. Si $|P|\le d$, $P$ solo tiene letras $\lambda_i$. Sirve la regla.
- En una unidad $E_i$ que sea pareja, $d=n_0-2i$. Es mayor que $s$ y de la misma paridad que $s$. Los cortes en número de letras de la vieja invertida mayores que $s$ son $s+1,s+3,\ldots,n_0+1$. Entonces $|P|\le d$ implica $|P|\le d-1$.
- En $[t\,g]$, $D=L_0$ y todo prefijo propio cumple $|P|\le n_0-1=d-1$.

En las dos últimas situaciones, ya reducidas a $|P|\le d-1$, completamos $P\cup\{r\}$ a $d$ letras viejas. Por (1), $\{g\}\cup(D\setminus\{r\})$ pesa al menos lo mismo que esas $d$ letras. Resulta

$$
 a(P)\le a(D)+a_g-2a_r\le a(D).
$$

**Si $a_g<2a_r$ y $r$ está suelta en $M$.** Ponemos $V=r\ U\ t$ y $V'=X\ [t\,g]$ como en el caso A de L, §5. Aquí $U$ ordena los bloques de $M$ sobre $K=L_0\setminus\{r\}$ y $X$ los de $N$ sobre $L_0$. El primer paso es protección. La pareja final del segundo paso tiene delante a $L_0$, que contiene todo prefijo propio de $V$.

Para cada pareja de $X$ hay que dominar también los prefijos *más cortos* que $D$. Si $K$ es vacío no hay parejas. En otro caso sea $h=\max K$. Si $U$ termina en el bloque de $h$, todo prefijo $P$ de tamaño a lo sumo $d\le n_0-2$ omite $h,t$. Basta entonces que $D$ contenga a $r,h$. Detallamos cómo se llega a ese punto.

1. Si $r$ es suelta en $N$, empezamos $X$ por $r$ y el bloque de $h$. Ante ese segundo bloque basta $D=\{r\}$. Si $[r\,h]$ es pareja, empezamos por ella. Si $[r\,y]$ es pareja con $y\ne h$ y $h$ es suelta, empezamos por esa pareja y $h$. En los tres casos terminamos $U$ en el bloque de $h$.
2. Quedan $[r\,y],[h\,v]$ en $N$. Empezamos $X$ por esas dos parejas. Para la segunda, $D=\{r,y\}$. Si $M$ tiene una pareja sin $h$, empezamos $U$ por ella y terminamos en el bloque de $h$. Entonces el tamaño dos no es corte de $V$. Si no hay tal pareja e $y$ está suelta en $M$, empezamos $U$ por $y$ y terminamos en el bloque de $h$. Todos los prefijos de hasta dos letras quedan cubiertos.
3. En el resto del caso 2, la única pareja de $M$ es $[h\,y]$. Empezamos $U$ por ella y ponemos el resto en peso creciente. El tamaño dos sigue sin ser corte. Para cada pareja posterior de $X$, $d\ge4$ y $D$ contiene a $r,h,y$. El prefijo de $V$ de tamaño $d$ contiene esas tres letras y las $d-3$ más livianas de las restantes de $L_0$. Pesa a lo sumo $a(D)$, igual que todo prefijo más corto.

Los órdenes que quedan libres son arbitrarios. Quedan probadas las dos transiciones.

**Por qué se cambia la construcción.** Sean las ternas $013$ y $234$ con pesos de las letras $(1,2,4,8)$. En el caso C original se llega a $V=[0\,1]\ 2$ y $V'=[2\,3]\ 0\ 1$ desde $V^-=0\ 1$. La ventana $[3,11]$ queda antes del primer corte positivo de valor 12. Nuestra primera rama coloca $[2\,3]$ al final y conserva el corte 3.

## 4. Inducción

Repetimos el argumento de L, §6. Mantenemos la letra máxima en una punta al terminar cada etapa. La palabra de una letra inicia la construcción. Si hace falta invertimos la disposición de partida para trabajar con la máxima al final y deshacemos la inversión en las salidas.

Si dos pasos más adelante se emparejan las dos letras que se agregarán, aplicamos §3. La primera letra nueva queda suelta en el paso intermedio porque dos puntos no pueden estar en dos ternas distintas. Si no hay ese par dos pasos más adelante y el paso siguiente no empareja las dos mayores, usamos protección. Dos palabras consecutivas no pueden emparejar ambas sus dos mayores, por la misma unicidad. Así, un emparejamiento de las dos mayores en el paso inmediato solo puede sorprender al inicio. Allí la palabra de dos letras tiene una sola pareja y sus cortes extremos sirven los de la palabra de una letra. Esto completa la inducción. El [Teorema 1](../../RESULTADO.md) da la conclusión sobre el vector $h$ al detener el borrado cuando queda una recta. $\square$

## 5. Control de ejemplos

La [revisión independiente por IA](REVISION_BASE_LIBRE.md) trata la prueba a mano. El programa es un control del autor.

El [programa](control_base_libre.py) reutiliza las disposiciones de L para la rama menor. Comprueba los bloques y las ventanas directamente. El [registro](control_base_libre.log) contrasta el test central con (1) en los 24 309 vectores no decrecientes de longitudes 1 a 8 con valores de 1 a 9. Para cada sistema de ternas rotulado de 3 a 7 puntos comprueba nueve elecciones de pesos, con posibles repeticiones en tamaños chicos. Suma 5000 pilas al azar de 8 a 12 puntos. Se recorren las tres comparaciones del paso doble y las ocho ramas del programa de L. Verifica también la falla de la regla previa en el ejemplo de §3. Estos controles ilustran la prueba a mano.

Desde la carpeta de la nota se reproduce con `python3 -B control_base_libre.py`.
