# Revisión independiente de Dos rayos iniciales

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

Dictamen favorable para la [versión corregida](FAMILIA_DOS_EJES.md). Revisión a mano, sin código del autor.

## Primera ronda. Construcción y separación

El orden físico separa al principio la primera letra del segundo rayo del resto de ese rayo. Esto no impide formar el primer bloque necesario, que solo agrupa letras del primer rayo. Cuando toca el turno del segundo, ya se ha retirado el primero entero. Las comparaciones se comprueban en sentido de borrado. Si se acorta un bloque, cada corte que subsiste se mantiene o disminuye en el peso de la letra que se acaba de retirar. Al pasar a otro rayo el corte de la nueva palabra proviene de un corte de la anterior, después de retirar la letra y fusionar las demás de su rayo. Las filas sin escalera no aportan monomios. En particular el argumento también vale al caer el rango.

En cada banda el hueco corresponde a la ausencia de un corte estrictamente dentro del tramo reservado al rayo en la primera sección. En la última, los dos grupos restantes se separan exactamente en $r_i$ si ambos tienen masa positiva. La primera coordenada elegida $a$ no supera $d_2$, lo que da la comparación de las dos segundas coordenadas en el único paso dudoso.

Bajo (1), los soportes no generadores de masa máxima son exactamente los rayos completos de esa masa, tanto en la restricción como en la contracción. En la restricción cada uno tiene al menos tres puntos, pues $\Lambda$ supera la suma de los pesos de dos puntos cualesquiera. El coeficiente inicial de cada contribución a la corrección del simplex es uno. Hay por tanto exactamente $t$ huecos en el primer grado afectado. Las pruebas de ausencia producen $t$ huecos distintos, y ninguna cara puede contener a la vez los dos primeros. La serie en la cara excede en ese grado la admitida para la contracción.

Para la pila, en una ventana abierta prohibida no puede haber siquiera un corte. Un solo bloque anterior debe cubrir por completo ese intervalo. Dos intervalos disjuntos de longitud $\Lambda-v>0$ requieren dos bloques distintos si ninguno puede ser más largo. La penúltima fila tiene a lo sumo uno de esa longitud y el resto son estrictamente menores. La cuenta no depende de qué rayo contenga al penúltimo punto.

## Segunda ronda. Objeción a la extensión

En la primera versión de §3 se afirmaba que una solución axial con $r_i=0$ para la cola daba automáticamente la proyección necesaria para recibirla. Esta solución controla la proyección en $y,z$, mientras que la pila de los dos rayos iniciales tiene espesores en $y$ y pide la proyección en $x,z$. Señalé la diferencia. El argumento de los dos primeros apartados no dependía de ella.

## Tercera ronda. Corrección

Ahora se impone por separado la condición en $x,z$. Se proporciona mediante la primera sección de una pila con espesores en $y$ y el refinamiento correspondiente, o por la cota de grado después de la dilatación uniforme. El corte necesario está en $[r_3,M-q_3]$, intervalo de longitud $d_3$. Si esa longitud alcanza el mayor salto de la lista, la presencia de un corte es automática. En las opciones de borde se puede tomar el primer o último corte. En pesos comunes con rayos de a lo sumo dos letras, antes de dilatar, todo punto de grado a lo sumo $|T|-3$ en la proyección $y,z$ cabe en la escalera de rayos porque el siguiente corte dista a lo sumo dos unidades. Esto justifica las dos proyecciones por argumentos separados.

La traslación en $y$ suma exactamente $d_1+d_2$ a las alturas locales. El último corte intermedio se sitúa en el intervalo pedido y la comparación de los dos primeros pares depende solo de $a\le d_2$. En la versión de §3, las hipótesis sobre masas máximas vuelven a asegurar que por el penúltimo centro pasa a lo sumo una recta capaz de proporcionar un bloque de la longitud necesaria. La objeción está resuelta.
