# Prompt de continuidad del 13 de diciembre

Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Continuá de forma autónoma la prueba de Stanley en corrango tres. Apuntá al caso general. Leé antes la [prioridad vigente](../../avances-2026-12-02/PROMPT_SIGUIENTE.md#prioridad-vigente), el [índice](../RESULTADO.md) y el [traspaso](../../avances-2026-11-30/TRASPASO.md). Este relevo resume la sesión del 13. No se obtuvo la prueba general.

## Lo que ya está resuelto

- **A mano.** El [lema de la cara reservada, §4](CARA_RESERVADA.md) da todas las unidades de $G_T^0$ para los tres vectores de [INDUCCION, §5](INDUCCION.md). En toda realización se tiene $L_T\ge C\ge32>31$. Las tablas requieren 9, 9 y 11 unidades. La pista de [UNIDADES](UNIDADES.md) sola falla en [realizaciones con sumas 130, 138 y 138](CONTROL_CUADRICULAS_M13.md). Pedía 143. Hay prueba para ambos bordes de las tres tablas.
- **Decisión de Alan.** El Teorema 4 queda en $m\le12$. No se auditó el resto de la base de $m=13$. No amplíes el enunciado. No lances $m=14$.
- **Con asistencia de cómputo.** [F′](CARA_COMPLETA.md) vale en todo tamaño para un color unitario. En el casi lápiz queda solo la cara. [La mezcla sin pavimento](MEZCLA_SIN_PAVIMENTO.md) permite rectas monocromas arbitrarias con las demás hipótesis indicadas, para $2\le m\le12$ y todo $n$. Para pedir dos caras del mismo ideal usá [DOS_CARAS_GRANDES](DOS_CARAS_GRANDES.md). Leé también [el obstáculo en diez](C2_DIEZ.md).
- **Con asistencia de cómputo.** [Hasta nueve exteriores](NUEVE_EXTERIORES.md) de peso común, pesos arbitrarios en una recta completa y hasta tres exteriores por rayo. Se controlaron 2.676 tablas. Los 5.352 ideales con pesos concretos son un control adicional. Para cualquier cantidad de exteriores hay condiciones suficientes en [RECTA_PERFILES](RECTA_PERFILES.md), [COLUMNAS_RAYOS](COLUMNAS_RAYOS.md) y [SUFIJO_RAYOS](SUFIJO_RAYOS.md).

## Ataque recomendado a H

H es el subproblema de un punto de peso excepcional entero arbitrario sobre un fondo de peso común. Sigue pendiente en geometría arbitraria sin umbral. Incluso cerrar H dejaría trabajo para Stanley con pesos generales.

1. Leé [RY, §§6 a 11](../../avances-2026-11-29/rayos/RESULTADO.md), [CREDITO_RAYOS](CREDITO_RAYOS.md) y [FINAL_RAYOS](FINAL_RAYOS.md). En cada final calculá sus propios $k,h,Z,b$. Usá la cota mejorada con $\Phi_b(h)$ y $\binom J2$. Fijá $q$ antes de las ofertas. Recortá los ceros terminales. La revisión clave para la contabilidad es [REVISION_CREDITO_FLUJO](REVISION_CREDITO_FLUJO.md).
2. **Pista sin verificar.** Intentá extender el corolario de FINAL_RAYOS de $b\le1$ a $b\ge2$ sin imponer tamaño mínimo. Empezá por $b=2$ y $H\le g_2+1$. El máximo $\Phi_b$ concentra todos los huecos en una frontera y la suma de $Z(j)$ vuelve a cobrarlos en cada salida. Estimá la pérdida real de la primera ronda. Marcá qué huecos quedaron todavía bajo filas libres. En las rondas siguientes usá el número de niveles que sobrevivieron. Compará con el [presupuesto diferido](../h-salto/RESULTADO.md). No supongas que un hueco usado en una salida queda ocupado.
3. Si hay una exterior muy larga, probá el [salto de la cadena forzada](../h-salto/RESULTADO.md) y los corolarios 18 y 19 de RY. No traslades el crédito de las primeras rondas a un tablero perforado nuevo sin probar sus cotas de entrada. Consultá [ASINTOTICO](../h-salto/ASINTOTICO.md) para las ramas sin umbral efectivo.
4. En [CAPAS_RAYOS](CAPAS_RAYOS.md) hay otra familia de pruebas a mano. El diseño de cuatro grupos de 29 descarta todos los recortes de esa receta. Lo cubre RY, Teorema 10. Las dos verticales de FINAL_RAYOS también están cubiertas. Un fallo del presupuesto, un fallo de un algoritmo y un contraejemplo a H son afirmaciones distintas.

## Vía de varios pesos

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
