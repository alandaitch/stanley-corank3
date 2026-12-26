# Revisión independiente de la prueba de base libre

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

Leí la demostración y los antecedentes. No leí el código del autor. Esta revisión se refiere a la prueba a mano. No audité las corridas ni sus registros. No hay prueba general.

## Primera lectura

**Veredicto.** La demostración de los §§1–4 es correcta en el marco de L, con pesos positivos. Se puede explicitar que el orden y las letras máximas se refieren al índice, incluidos los empates. La condición (1) solo compara conjuntos de igual tamaño. No presupone que un conjunto de más letras pese más.

- La comparación extrema (2) es necesaria aun con solapamientos. Para la suficiencia se cancelan las intersecciones. Propuse el test central. La diferencia de las cotas al aumentar $j$ cambia de signo en el centro, con posible empate. Por inducción cada máximo incluye la cota del peso anterior.
- La ventana no cubierta cae estrictamente en un hueco. Para una pareja sin $g$, si $|P|\ge d+1$ basta comparar por (1) tras elegir un subconjunto de $P$ de tamaño $d+1$ y agregar $g$. Es decisivo que $g$ no esté en $D$. Pedí aclarar que se permiten sueltas tras la letra nueva cuando ella misma está suelta. Con $|P|\le d$ la ampliación de $P$ deja sin usar la máxima de la diferencia si $P$ tiene algún elemento fuera de $D$. Si no, basta la inclusión.
- La construcción protegida sirve para todo orden del medio. En la rama $a_g\ge 2a_r$, la igualdad no abre huecos prohibidos. En la rama menor con $r$ emparejada, los tamaños previos a $E_i$ son $n_0-2i$, mayores que $s$ y de su paridad. Tras invertir, ningún corte viejo de esos tamaños existe. Pedí recordar que la ampliación de $P\cup\{r\}$ solo se hace con $|P|\le d-1$. El conjunto con $g$ pesa al menos lo de la ampliación por (1), incluso si $t$ está en $P$. De aquí se obtiene la diferencia $a_g-2a_r$. También sirve para la pareja final. Con $b=1$ no hay unidades que elegir. Con $s=0$ el argumento de paridad sigue valiendo.
- Con $r$ suelta, si $U$ termina en el bloque de $h$, la primera aparición posible de ese bloque está en el lugar $n_0-1$ de $V$ o después. Un prefijo de tamaño a lo sumo $n_0-2$ lo omite. El único caso con $U$ que no acaba allí está cubierto por las letras restantes más livianas. Si $K$ es vacío no hay segunda pareja.
- La etapa doble impide que la siguiente palabra vuelva a emparejar las dos mayores. Una etapa simple no deja esa situación, porque se habría elegido la doble. El arranque con dos letras emparejadas sirve por los cortes extremos. El peso final no participa en las ventanas.

**Alcance y antecedentes.** El régimen y la protección ya están en T3, §5.4. El paso doble y la inducción son los de L, §§5–6. El criterio del intervalo abierto está en TRES_PAREJAS, §2. La diferencia es que la demostración cubre bases intermedias sin exigir pesos casi iguales. No hallé en esos antecedentes esta extensión. La restricción de longitud importa. El Ejemplo B de L, §7, satisface (1) y falla con una recta de cuatro puntos.

La monotonía por sí sola tampoco alcanza. En el Fano de DOMINANCIA_DE_UN_LADO, §5, para $a_i=21+i$ las parejas de la última palabra pesan a lo sumo 48. La pareja de masa 49 de la penúltima palabra no puede ir en una punta, pues su ventana $[49,75]$ no contiene un corte nuevo. Por inversión queda el orden de masas $44,49,22$. Su palabra anterior tiene masas $43,23,24$. Si termina en una suelta hay un corte 66 o 67. Si termina en pareja hay un corte 47. Ninguna de esas ventanas de ancho 25 contiene 44 ni 93 ni otro corte nuevo.

## Segunda lectura

La versión revisada incorpora el test central y las dos aclaraciones solicitadas. El ejemplo de cinco pesos se entiende sobre las letras, con un último punto adicional de peso libre. En el ejemplo agregado al final del §3 hay una errata de incidencia. Deben figurar las ternas $013$ y $234$. Con $012$ la primera palabra de dos letras tendría una pareja. Con $013$ las disposiciones y la ventana $[3,11]$ son correctas. La corrección no cambia la demostración.

## Comprobación de las correcciones

Confirmo que la versión final revisada dice $013$ y $234$, y que la lista del §1 es de pesos de las letras. No quedan objeciones a la prueba a mano.
