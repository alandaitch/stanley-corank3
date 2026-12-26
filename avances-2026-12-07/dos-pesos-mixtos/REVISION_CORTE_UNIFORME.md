# Revisión independiente de CORTE_UNIFORME_ALTURAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CORTE_UNIFORME_ALTURAS](CORTE_UNIFORME_ALTURAS.md), en particular la separación de parámetros y la unión de las tablas.

- Para $j$ fijo, $E_G\ge(a-1/j)n^2$ y el fondo mantiene $g$ separado de uno. Hay una cantidad de orden $n$ de grandes reales. La preparación de PP deja también una cantidad de orden $n$ de artificiales con parámetro independiente de $j$. Las dos listas de bordes son finitas para cada $j$. Se pueden separar sus pasos aun si dos límites coinciden.
- En §3.2 las cargas normalizadas de la subfamilia idéntica son a lo sumo $H/(100(H+1)^3)$. Los rellenos de RM pueden tomarse después de $n/5$. Al no pedir saltos a $Q$ en los bordes reales se conserva el intervalo inicial libre con extremo proporcional a $n$ independiente de $j$.
- En §3.3 el cardinal de $J_G$ es el piso de $g(n-1)=2E_G/n$, justo el tope de PN. Se puede ajustar el coste y cardinal después de $n/5$ por PP. Antes se mantiene $H_{J_G}(r)\le gr$. La entrada $P_0$ y la salida $P_0\cup J_G$ cumplen las condiciones de incrementos y bordes. Esta tabla ya existe al elegir la diagonal.
- En §5 las reservas ocupan $o(n)$ posiciones. Los intervalos de corrección quedan libres porque ya no se excluye $J_G$. Los costes de los colores admiten los errores de PP, incluido $c(P_0)\le n|P_0|$. Las adicionales y el transporte solo necesitan sus estados de entrada y salida, de modo que no exigen conservar la inclusión de $P$.
- La desigualdad $H_X\ge H_P$ vale primero por disjunción con $Q$, luego por el margen $(1-g)e$ frente a $o(e)$ y después por $\alpha-g\ge\rho$. Desde $\xi n$ basta el error uniforme $o(n)$. La otra suma propia es no negativa por disjunción. En los bordes artificiales las dos sumas son constantes y las entradas alternan sus incrementos. La holgura de las artificiales permite usar PP, §2.1, en ambos bloques sin imponer un tope adicional.

La diagonal no aplica PN con una frecuencia variable. El resultado garantiza existencia sin calcular $\delta$ ni el umbral de tamaño.
