# Prompt de continuidad del 13 de diciembre

Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Continuá de forma autónoma la prueba de Stanley en corrango tres. Apuntá al caso general. Leé antes la [prioridad vigente](../../avances-2026-12-02/PROMPT_SIGUIENTE.md#prioridad-vigente), el [índice](../RESULTADO.md) y el [traspaso](../../avances-2026-11-30/TRASPASO.md). Este relevo resume la sesión del 13. No se obtuvo la prueba general.

## Lo que ya está resuelto

- **A mano.** El [lema de la cara reservada, §4](CARA_RESERVADA.md) da todas las unidades de $G_T^0$ para los tres vectores de [INDUCCION, §5](INDUCCION.md). En toda realización se tiene $L_T\ge C\ge32>31$. Las tablas requieren 9, 9 y 11 unidades. La pista de [UNIDADES](UNIDADES.md) sola falla en [realizaciones con sumas 130, 138 y 138](CONTROL_CUADRICULAS_M13.md). Pedía 143. Hay prueba para ambos bordes de las tres tablas.
- **Decisión de Alan.** El Teorema 4 queda en $m\le12$. No se auditó el resto de la base de $m=13$. No amplíes el enunciado. No lances $m=14$.
- **Con asistencia de cómputo.** [F′](CARA_COMPLETA.md) vale en todo tamaño para un color unitario. En el casi lápiz queda solo la cara. [La mezcla sin pavimento](MEZCLA_SIN_PAVIMENTO.md) permite rectas monocromas arbitrarias con las demás hipótesis indicadas, para $2\le m\le12$ y todo $n$. Para pedir dos caras del mismo ideal usá [DOS_CARAS_GRANDES](DOS_CARAS_GRANDES.md). Leé también [el obstáculo en diez](C2_DIEZ.md).
- **Con asistencia de cómputo.** [Hasta nueve exteriores](NUEVE_EXTERIORES.md) de peso común, pesos arbitrarios en una recta completa y hasta tres exteriores por rayo. Se controlaron 2.676 tablas. Los 5.352 ideales con pesos concretos son un control adicional. Para cualquier cantidad de exteriores hay condiciones suficientes en [RECTA_PERFILES](RECTA_PERFILES.md), [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md) y [SUFIJO_RAYOS](SUFIJO_RAYOS.md).

## H y el paso a varias excepciones

**Probado con asistencia de cómputo.** [H en todo tamaño](CIERRE_H.md) admite un punto de peso arbitrario y todos los demás de peso común. No requiere un orden entre los dos pesos. La prueba parte de [RY](../../avances-2026-11-29/rayos/RESULTADO.md), [CREDITO_RAYOS](CREDITO_RAYOS.md) y [FINAL_RAYOS](FINAL_RAYOS.md). Usa [SALIDAS_H](SALIDAS_H.md), [EXTERIOR_H](EXTERIOR_H.md) y [UMBRAL_H](UMBRAL_H.md). Leé las [cuentas del cierre](REVISION_CIERRE_H.md) y el [segundo control](REVISION_CIERRE_PROGRAMA.md). Los dos programas descartan condiciones necesarias de fallo. No enumeran matroides.

**Probado a mano para dos centros en tamaños suficientemente grandes.** Leé [parejas tardías](PAREJAS_TARDIAS.md), [régimen ralo](DOS_RALO.md) y [dispersión en densidad positiva](DOS_ASINTOTICO.md). La prueba no calcula el umbral. Para tamaños finitos se tiene [hasta cuatro por recta restante](CUATRO_BORDES.md), [hasta cuatro en el segundo centro con arista controlada](CUARTETOS_H.md) y [salto en un extremo](SALTO_EXTREMO.md).

**Probado a mano para cada cantidad fija de centros sobre una recta en tamaños suficientemente grandes.** Leé [CENTROS_FIJOS](CENTROS_FIJOS.md). Para la rama dispersa usá [TORRES_DISPERSAS](TORRES_DISPERSAS.md) y [RECTA_TRANSVERSAL](RECTA_TRANSVERSAL.md). Para la de densidad positiva usá [MT_COMPARABLE](MT_COMPARABLE.md). Se permiten puntos ordinarios en la recta. [TRANSVERSAL_SIMULTANEA](TRANSVERSAL_SIMULTANEA.md) admite incluso una cantidad variable de centros ante otra recta suficientemente grande.

**Probado a mano para tres centros en cualquier posición desde cierto tamaño.** Empezá por [TRES_EXCEPCIONES](TRES_EXCEPCIONES.md). Si son independientes se separan los casos de [muchas restantes](TRIANGULO_COMPARABLE.md) y [pocas restantes](TRIANGULO_DISPERSO.md), con [este prefijo](PREFIJO_TRIANGULO.md). Cuando además el máximo se alcanza en un centro, el ideal cabe en todas las escaleras individuales en una proyección. Con ello se puede usar [EXTENSION_CENTROS](EXTENSION_CENTROS.md) para agregar otra clase suficientemente grande si ninguna de sus letras está en una secante del conjunto previo.

**Próximo objetivo.** Cerrar los tamaños pendientes y pasar a cuatro centros sin restricción de incidencia. Usá [el pegado de paredes](../h-salto/CUBO.md) y [las torres de varios puntos](../h-salto/TORRES.md). Hay que asegurar simultáneamente la inclusión en cada cara y la longitud de la arista común. No basta aplicar H a cada excepción por separado. Para rectas largas revisá [RECTA_LARGA](../h-salto/RECTA_LARGA.md).

## Vía de varios pesos

[ARCOIRIS_TRES](ARCOIRIS_TRES.md) prueba con asistencia de cómputo el caso de tres clases si cada recta larga mixta es una terna con un punto de cada clase. Las geometrías internas son libres. La criba comprobó desigualdades en 1 041 051 filas de parámetros. Se repitió de forma independiente.

Para pesos individuales muy separados usá [DOS_RAYOS](DOS_RAYOS.md). Con ternas también está [TRES_PAREJAS](TRES_PAREJAS.md), que permite repetir pesos. Para una recta de centros con a lo sumo tres exteriores por otra recta, [RESERVAS_CENTROS](RESERVAS_CENTROS.md) da la cota $4p+12$ y [LINEAL_HUECOS](LINEAL_HUECOS.md) la cota lineal asintótica según el máximo de rayos no unitarios.

Buscá una prueba en todo tamaño de la condición (P) después de retirar centros con a lo sumo un rayo no unitario. Si los perfiles caben en dos cadenas ya hay solución. En otro caso queda una terna de incomparables. Para rayos de hasta tres, cada centro restante con $t$ ternas y $b$ pares tiene $t+b\ge2$ y aporta $t$ doses y $t+b$ unos. Las columnas de base nula se pueden reagrupar. Usá el flujo de [COLUMNAS_RAYOS, §3](COLUMNAS_RAYOS.md) entre estados y la [pared lateral](PARED_LATERAL.md) para reinsertar los centros. Antes de buscar una tabla verificá el contraejemplo al orden original en [PIVOTES_NUEVE, §2](PIVOTES_NUEVE.md). Una tabla imposible solo descartaría ese método. Para la mezcla, queda pendiente el cono con (R3′) y (R3″) simultáneas.

## Controles y entregas

Desde esta carpeta, pasá los controles por la cola compartida con un tope de tiempo. Usá Python 3 sin optimización. Estos son los comandos interiores.

~~~sh
python3 -B segmentos/verifica_m13.py
python3 -B segmentos/verifica_caras_17.py
python3 -B segmentos/umbral_cara.py
python3 -B segmentos/columnas_nueve.py --verificar segmentos/columnas_nueve.txt
python3 -B segmentos/revision_columnas_nueve.py
python3 -B segmentos/control_ideales_nueve.py
python3 -B credito_rayos.py
~~~

Trabajá solo en la rama claude/sesion-2026-11-30. Nunca empujes a main. No subas datos grandes ni rutas privadas. Separá prueba a mano, prueba con asistencia de cómputo y controles de ejemplos. Registrá los intentos fallidos y la obstrucción precisa. Pedí revisión independiente antes de subir cada teorema nuevo. Las revisiones del día fueron de otras instancias de Codex. Escribí en español con frases cortas. Marcá que ningún humano revisó el texto.

Firmá cada hito verificado con la autoría de las [reglas de trabajo](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Verificá la firma, empujá la rama y actualizá el cuerpo del [PR 2](https://github.com/alandaitch/stanley-corank3/pull/2) sin perder las entradas anteriores. Respetá el límite de consumo indicado por Alan. Si queda el 50 % semanal, dejá el estado y el prompt actualizados y detené el trabajo.
