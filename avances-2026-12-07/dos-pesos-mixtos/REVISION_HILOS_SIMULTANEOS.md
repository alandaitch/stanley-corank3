# Revisión de Hilos simultáneos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Una instancia propuso la prueba y otra revisó a mano el borrador antes de ver el control del autor. Esta ronda confirma la proposición con sus dos restricciones de partida. Las parejas libres deben tener hilos en una misma pila y cada centro nuevo debe preceder al segundo extremo de su par. La proposición no afirma que todo par libre tenga tal hilo.

1. La linealidad persiste porque los pares son distintos y libres. Los nuevos puntos no se repiten. Cuando $z$ precede incluso al primer extremo $a$, la única palabra que recibe una pareja sigue siendo la de $b$. Cuando $h=b$, necesariamente $a<z$ y se aplica la Proposición 4. Para $h<b$ verifiqué que el corte doble en $P$ tiene los dos servidores requeridos y que los demás prefijos quedan del lado correcto por la diferencia de cardinalidad a lo sumo uno.
2. La afirmación de los dos representantes incluye los dos extremos y la igualdad con el hilo. Para $X=Q_i$ se debe elegir al predecesor del hilo y no un predecesor arbitrario. Para $X$ estrictamente a un lado, la cota sobre el tamaño de $Y$ da exactamente el representante necesario. Cuando el segundo extremo que hay que preservar es $h$, los servidores anteriores se alcanzan en la apertura y toda letra antigua de esa fila es menor que $z$. Las comparaciones se conservan al agregar una misma letra, también para la dominancia bilateral.
3. Si dos pares comparten segundo extremo, el prefijo justo después de la letra que se fusiona desaparece sin $z$. Un par posterior a esa letra usa sus dos servidores con $z$. Uno anterior conserva ambos sin $z$. El orden decreciente de los segundos extremos evita el caso de exigir conservación más allá de la fusión.
4. En el ejemplo, el par $37$ es libre. Revisé las posibilidades de primer bloque en las filas 5, 6 y 7. La inversión simultánea conserva el servicio por complementos. La pila exhibida sí sirve. Para el hilo interior se puede pasar de $01$ a $014$, luego a $0123$ y de ahí a cualquiera de los dos servidores indicados.

Tras la revisión se volvió a ejecutar el control del autor. Coincidió su registro. Esta repetición no constituye una implementación independiente.
