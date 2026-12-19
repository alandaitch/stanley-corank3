# Criterios independientes de los pesos: alcance y límite

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resumen

Buscamos quitar las cotas de multiplicidad. El caso modelo tiene rango tres, rectas de hasta tres puntos y todos los pesos distintos. El marco de esta nota es la pila real. Cada fusión es una terna real. Los puntos se insertan por peso no decreciente, salvo el último, que es libre. Solo se eligen ese último punto y el orden de cada palabra. La nota no estudia otros órdenes de inserción.

Probamos a mano dos criterios exactos.

- La Proposición 1 decide si una transición vale para todo vector de pesos con un orden dado.
- La Proposición 2 decide lo mismo en el régimen de pesos casi iguales.

Después medimos su alcance por cómputo. Es un registro de intentos. No hay teorema nuevo sobre Stanley.

- Insertar por peso no decreciente no alcanza. Falla en un plano de Fano con pesos casi iguales (§5).
- Dejar libre el último punto repara los 30 planos de Fano etiquetados.
- Una etiqueta de $STS(9)$ no admite palabras válidas para todo peso, con ningún último punto. Con pesos casi iguales admite ocho de los nueve.
- Con pesos concretos al azar siempre apareció una pila real con algún último punto.

Conclusión: dentro de ese marco, las palabras deben depender de comparaciones entre sumas de pesos. No basta el orden de los pesos. No hay contraejemplo a Stanley.

## 2. Marco

Usamos las pilas de palabras de [PARES_SATURADOS_POR_DOBLES, §2](PARES_SATURADOS_POR_DOBLES.md). Los puntos son $0,\dots,m-1$. Se insertan en ese orden. Los pesos $a_0\le a_1\le\cdots\le a_{m-2}$ son enteros positivos. Las Proposiciones 1 y 2 admiten empates. Los datos del §5 sobre $T_2$ usan pesos distintos. El peso del último punto es arbitrario, porque su letra no aparece en ninguna palabra.

La palabra $V$ del punto $j$ ordena las letras $0,\dots,j-1$. Fusiona las parejas alineadas con $j$. La palabra $V'$ del punto $j+1$ agrega la letra $j$, de peso máximo $w=a_j$. La *ranura* $k$ separa las primeras $k$ letras del resto. Es un corte si no parte una pareja. Llamamos $S_k$ y $S'_k$ a los conjuntos de las primeras $k$ letras de $V$ y de $V'$. Escribimos $m(S)$ para la masa de $S$.

Para un conjunto $S$ y un umbral $t$, sea $c_t(S)$ la cantidad de elementos de $S$ mayores o iguales que $t$. Escribimos $S\preceq S'$ si $c_t(S)\le c_t(S')$ para todo $t$. Con cardinales iguales es el orden de Gale.

Por el Lema 1 de la nota citada, la transición vale si y solo si ningún corte de $V$ cae en la zona de un bloque de $V'$. Una letra suelta tiene zona vacía. Una pareja de $V'$ que ocupa las ranuras $k$ a $k+2$ tiene zona
$$
 \bigl(m(S'_k),\ m(S'_{k+2})-a_j\bigr).
$$

## 3. Criterio exacto para todo peso

**Proposición 1.** Sean $S$ el prefijo de un corte interior de $V$ y $A\subset B$ los prefijos de una pareja de $V'$. Para $0\le t\le j$ ponemos
$$
 x_t=c_t(S)-c_t(A),\qquad y_t=c_t(B)-1-c_t(S).
$$
Son equivalentes:

1. Ningún vector de pesos no decreciente pone el corte $m(S)$ en la zona de la pareja.
2. Ningún $t$ tiene $x_t>0$ e $y_t>0$. Además $x_ty_{t'}-y_tx_{t'}\le0$ para todo par $t,t'$ con $x_t>0\ge y_t$ e $y_{t'}>0\ge x_{t'}$.

*Prueba.* Escribimos $a=\sum_t\lambda_tu_t$ con $u_t$ el indicador de $\{t,\dots,j\}$ y $\lambda_t=a_t-a_{t-1}\ge0$. Entonces $m(S)-m(A)=\sum\lambda_tx_t$ y $m(B)-a_j-m(S)=\sum\lambda_ty_t$. El corte cae en la zona si las dos sumas son positivas. Las desigualdades son estrictas. Un $\lambda_0$ positivo pequeño no las altera. Tampoco las altera una aproximación racional de los $\lambda_t$. Un múltiplo común da pesos enteros positivos. Hay que decidir si una combinación no negativa de los vectores $(x_t,y_t)$ cae en el cuadrante abierto.

Si un vector está en el cuadrante, la respuesta es sí. Si dos vectores $p,q$ de los tipos indicados tienen $p\times q>0$, una combinación de ambos cae en el cuadrante. Recíprocamente, tomemos una combinación en el cuadrante sin esos casos. Quitamos los vectores con las dos coordenadas no positivas. Sean $p'=(X,-Y')$ y $q'=(-X',Y)$ las sumas de los dos tipos. La combinación da $X>X'\ge0$ e $Y>Y'\ge0$. Por bilinealidad $p'\times q'=XY-X'Y'\le0$. Es una contradicción. $\square$

**Corolario.** La transición vale para todo peso si y solo si cada pareja nueva cumple 2 con cada corte interior viejo.

- Si $|S|=|A|=k$, la condición 2 equivale a $S_k\preceq S'_k$. En efecto $(x_0,y_0)=(0,1)$.
- Si $|S|=|A|+1$, equivale a $S'_{k+2}\preceq S_{k+1}\cup\{j\}$. En efecto $(x_0,y_0)=(1,0)$.
- En general, si $|S|-|A|=d$ entonces $(x_0,y_0)=(d,1-d)$. Con $d\le-1$ o $d\ge2$ sus coordenadas tienen signos opuestos. La condición 2 compara entonces ese vector con los del otro tipo.

**Lema (emparedado).** Si $S_k\preceq S'_k\preceq S_{k-1}\cup\{j\}$ para todo $k$, la transición vale para todo peso y toda fusión.

*Prueba.* Las hipótesis dan $m(S_k)\le m(S'_k)\le m(S_{k-1})+a_j$. Sea $l$ un corte de $V$. Las masas $m(S'_l)$ y $m(S'_{l+1})$ están en $[m(S_l),m(S_l)+a_j]$. Una de las ranuras $l,l+1$ es corte de $V'$. $\square$

El emparedado contiene el orden maestro: insertar $j$ en cualquier lugar de $V$ lo cumple. Por el criterio de tablas, el emparedado equivale a $(V,j)\le V'\le(j,V)$ en el orden de Bruhat. Aquí $(V,j)$ y $(j,V)$ son las dos inserciones extremas de la letra nueva.

## 4. Régimen casi igual

Tomemos $a_x=W+\varepsilon_x$ con $0\le\varepsilon_0\le\cdots\le\varepsilon_j\le E$. Escribimos $\varepsilon(S)$ para la suma sobre $S$.

**Proposición 2.** Supongamos $W>(j+1)E$. La transición vale si y solo si cada pareja de $V'$ en las ranuras $k$ a $k+2$ cumple lo siguiente.

- (L) La ranura $k$ no es corte de $V$, o $\varepsilon(S_k)\le\varepsilon(S'_k)$.
- (R) La ranura $k+1$ no es corte de $V$, o $\varepsilon(S'_{k+2})\le\varepsilon(S_{k+1})+\varepsilon_j$.

*Prueba.* La zona es $\bigl(kW+\varepsilon(S'_k),\ (k+1)W+\varepsilon(S'_{k+2})-\varepsilon_j\bigr)$. Un corte de $V$ en la ranura $l$ vale $lW+\varepsilon(S_l)$ con $0\le\varepsilon(S_l)\le lE$. Para $l\le k-1$ es menor que $kW$. Para $l\ge k+2$ es al menos $(k+2)W$, que supera el fin de la zona. Para $l=k$ está antes del fin de la zona. Cae en ella si y solo si falla (L). Para $l=k+1$ está después del comienzo. Cae en ella si y solo si falla (R). $\square$

La condición (L) compara prefijos de $k$ letras: el nuevo pesa al menos lo que el viejo. La condición (R) compara los sufijos posteriores a la pareja, de $j-k-1$ letras: el nuevo pesa al menos lo que el viejo.

Miremos la letra de lugar $k+1$ de $V$. Hay tres casos.

- Es una letra suelta $u$. Se piden (L) y (R). Restando, la pareja nueva pesa a lo sumo $\varepsilon_u+\varepsilon_j$.
- Es la primera letra de una pareja de $V$. Esa pareja tiene $k$ letras antes, como la nueva. Solo se pide (L).
- Es la segunda letra de una pareja de $V$. Esa pareja tiene $j-k-1$ letras después, como la nueva. Solo se pide (R).

**Criterio casi igual.** Reemplazamos las sumas por $\preceq$: $S_k\preceq S'_k$ en (L) y $S'_{k+2}\preceq S_{k+1}\cup\{j\}$ en (R). Es la condición exacta para valer con todo $\varepsilon$ no decreciente. En efecto, escribimos $\varepsilon=\sum_t\mu_tu_t$ con $\mu_t\ge0$. Entonces $\varepsilon(S'_k)-\varepsilon(S_k)=\sum_t\mu_t\,(c_t(S'_k)-c_t(S_k))$. Es no negativa para todo $\mu$ si y solo si cada coeficiente es no negativo. Lo mismo vale para (R).

**Corolario.** Supongamos que una sucesión de palabras cumple el criterio casi igual en todas las transiciones. Entonces la pila real es anidada para todos los pesos $W+\varepsilon_x$ con ese orden y $W>mE$. El matroide es de rango tres con rectas de hasta tres puntos. Por la Proposición 1 de [PARES_SATURADOS_POR_DOBLES, §2](PARES_SATURADOS_POR_DOBLES.md) y la cuenta de la serie de ese mismo §2, el vector $h$ del dual de la expansión es una O-sucesión pura.

## 5. Cómputo

El [programa de control](control_criterio_sin_pesos.py) hace búsquedas exhaustivas. Todo lo que sigue está comprobado por ese programa. No hay prueba a mano de estos datos.

- **Criterios.** En 6000 transiciones al azar, la condición 2 coincide con la ventana. Cuando vale, 30 vectores de pesos por caso cumplen la ventana. Cuando falla, el programa exhibe un peso que la viola. La regla de sumas de la Proposición 2 coincide con la ventana en otros 6000 casos.
- **Fano con inserción por peso.** Hay 30 planos de Fano etiquetados. Con el criterio exacto, 22 tienen solución y 8 no. Con el criterio casi igual, 27 tienen solución y 3 no.
- **Fano con último punto libre.** Movemos un punto $f$ al final y conservamos el orden de los demás. Para cada $f$, 22 etiquetas tienen solución exacta y 27 tienen solución casi igual. Las 30 etiquetas tienen solución exacta para algún $f$. Dos etiquetas admiten un único $f$. Con el criterio casi igual cada etiqueta admite al menos cinco.
- **El plano $T_2$.** Sus ternas son $014,023,056,125,136,246,345$. Tomamos pesos $10^6+\varepsilon_x$ con $\varepsilon$ distintos e inserción por peso. En 400 vectores al azar hubo pila real exactamente cuando $\varepsilon_3+\varepsilon_4\le\varepsilon_0+\varepsilon_5$. Con empates la equivalencia es falsa: $\varepsilon=(0,1,2,2,8,9,10)$ tiene pila real. Lo halló la revisión. En los 350 casos sin pila, cualquier otro último punto da una pila.
- **Una etiqueta de $STS(9)$.** Sus ternas figuran en el programa. No tiene solución exacta para ningún último punto. Tiene solución casi igual para todo $f\ne3$. Con 300 vectores de pesos al azar, hubo pila real para todo $f\ne3$ en los 300 casos y para $f=3$ en 280.

~~~text
python3 ~/skills-compartidos/compartido/cola.py --gb 1 --nombre stanley-criterio -- python3 -B avances-2026-12-07/dos-pesos-mixtos/control_criterio_sin_pesos.py
~~~

## 6. Lectura

- El orden de los pesos no determina las palabras. En $T_2$ la inserción por peso exige una desigualdad entre sumas. En la etiqueta de $STS(9)$ ninguna sucesión de palabras sirve para todos los pesos, aunque cada vector probado tuvo su pila.
- En $T_2$ el último punto libre es necesario. El peso del último punto no afecta la pila. Por eso la falla de $T_2$ ocurre con ese punto en cualquier lugar del orden de pesos. Ninguna regla que fije el lugar del último punto sirve siempre.
- El régimen casi igual aísla un problema combinatorio sin pesos. Tuvo solución en todos los casos probados con un último punto adecuado. No hay prueba general.
- Las condiciones nacen solo en las parejas nuevas.
- Un argumento general debe elegir las palabras con las masas reales. Los criterios de esta nota sirven como test de cada propuesta.

Estos datos no contradicen la conjetura. Limitan, dentro del marco de la pila real con inserción por peso, los métodos que ignoran los valores de los pesos.

[Revisión independiente](REVISION_CRITERIO_SIN_PESOS.md).
