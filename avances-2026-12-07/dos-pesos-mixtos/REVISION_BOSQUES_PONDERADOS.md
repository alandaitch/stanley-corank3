# Revisión de Bosques de centros con marcas de pesos arbitrarios

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Recuperación y recorrido

Revisión a mano, independiente y sin consultar código del autor. Consideré las posiciones posibles de $p$ relativas al intervalo de masa $D$. Si ya está a la derecha y lo sustituye la letra entrante, la nueva copia de masa $P$ desplaza el tramo anterior a la sustitución en $P$ y el posterior en $W$. Si estaba a la izquierda, el desplazamiento tras la sustitución es $W-P$ hasta la nueva inserción de $p$ y después $W$. Antes de ambos movimientos es cero. Esto cubre también listas vacías y una sustitución pegada al borde. Cuando $p$ es la letra que entra solo se produce el desplazamiento $P=W$ desde su posición de llegada.

El cierre derecho borra exactamente la frontera de masa local $D$. La cota para el último bloque antiguo implica que todos los otros cortes antiguos se sirven por el primer corte nuevo no menor, todavía disponible, y su avance local es a lo sumo $K-1$ por integralidad. Con el desplazamiento exterior queda acotado por $W$ incluso cuando $P=K-1$. El antiguo $D$ se sirve al otro lado de la fusión. El argumento reflejado conserva los extremos por complementariedad. Para preparar el borde se puede exigir el bloque de la futura marca en el lado opuesto al pago entrante o reutilizar el propio lado si coinciden. El caso de lista local de una sola letra tampoco exige dos posiciones.

El recorrido en profundidad cumple la desigualdad necesaria porque el vértice inmediatamente anterior a un nuevo hijo está en el subárbol de su progenitor. El último del recorrido no aporta ninguna ventana, por lo que se admite su peso libre.

## Ronda 2. Dos progenitores y entrada

En un retorno desde una estrella lateral, el corte antiguo $D$ puede seguir presente, y el testigo $D-u$ tiene avance global $W-u$. Aquí se usa realmente la hipótesis adicional $W\ge u$. Si se pasa entre hijos directos consecutivos, ese corte ya estaba borrado y el testigo para los demás usa solo $K-1$. En el borde opuesto, un cambio entre hojas del mismo progenitor requiere que la marca inicial nueva no exceda la anterior para garantizar un corte local positivo al retroceder. El orden no creciente de las marcas lo asegura, incluso con empates. La antigua frontera cero estaba borrada. Insertar por fuera de la pareja conserva los cortes exteriores sin mover al progenitor del lado opuesto. La reflexión al avanzar en el camino conserva todas estas propiedades.

Para $Q$ uniforme, las cajas de Reducción de pesos, §5, tienen los dos índices de corte en un intervalo donde una fusión de parejas disjuntas conserva al menos un corte. Así la primera lista real sirve después de preparar la arista. Para rectas con un solo centro y varios puntos de $Q$, la prueba solo usa el grupo completo y su cota $K$, junto con la hipótesis explícita sobre la primera proyección. No se aplica sin más la entrada uniforme a grupos de tres o más letras. Las aristas de dos centros siguen siendo ternas. No se necesitan otros pagos con centros anteriores porque en cada componente solo hay un progenitor para cada vértice distinto de la raíz.

## Ronda 3. Precisiones

Se sugirió explicitar pureza y grado del ideal inicial de la variante y precisar que la última letra libre del recorrido no exige monotonía en su arista de llegada. Ambas condiciones quedaron aclaradas. Dictamen favorable al enunciado actual.
