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

**Cuatro excepciones.** En geometría de ternas ya hay prueba en todo tamaño. Leé [CUATRO_TERNAS](CUATRO_TERNAS.md) y [CUATRO_SECANTES_LIVIANAS, §6](CUATRO_SECANTES_LIVIANAS.md). La parte de hasta nueve puntos usa el resultado asistido C9. Para rectas mayores hay avances en [CUATRO_PESADAS](CUATRO_PESADAS.md), [SECANTE_UNICA_LARGA](SECANTE_UNICA_LARGA.md), [CUATRO_EXTERIORES](CUATRO_EXTERIORES.md) e [INTERCALAR_MARCAS](INTERCALAR_MARCAS.md). No se cubrió toda geometría.

**Próximo objetivo para cuatro.** Trabajá con varias secantes que no cumplan los límites de [SECANTES_LOCALES](SECANTES_LOCALES.md) ni los de [SECANTES_DISPERSAS](SECANTES_DISPERSAS.md). Usá [el pegado de paredes](../h-salto/CUBO.md) y [las torres de varios puntos](../h-salto/TORRES.md). Hay que asegurar simultáneamente la inclusión en cada cara y la longitud de la arista común. No basta aplicar H a cada excepción por separado. Para rectas largas revisá [RECTA_LARGA](../h-salto/RECTA_LARGA.md).

## Vía de varios pesos

[ARCOIRIS_TRES](ARCOIRIS_TRES.md) prueba con asistencia de cómputo el caso de tres clases si cada recta larga mixta es una terna con un punto de cada clase. Las geometrías internas son libres. La criba comprobó desigualdades en 1 041 051 filas de parámetros. Se repitió de forma independiente.

**Pesos arbitrarios en las ternas.** Hay métodos que no necesitan una clase numerosa de peso común. Fijá un primer pivote y usá después el orden de peso no creciente. El grafo tiene una arista por cada pareja de una contracción, marcada por su piso.

- Si el grado es a lo sumo dos, hay [un giro para cada ciclo](GIRO_CICLOS.md). Se puede separar además por pisos sin aristas. En [FRONTERAS_GRUPOS](FRONTERAS_GRUPOS.md) el grafo puede ser conexo y tener muchas parejas pesadas en un mismo piso.
- Para cada piso mirá las componentes de la unión de los emparejamientos desde ese piso en adelante. [COMPONENTES_FUTURAS](COMPONENTES_FUTURAS.md) pide una pareja pesada como máximo por componente y un testigo al avanzar. [COMPONENTES_HACIA_ATRAS](COMPONENTES_HACIA_ATRAS.md) levanta cualquier orden nuevo cuando la pareja es la única, contando las ligeras. El corolario cubre dos parejas en bosques de exteriores cuando se borran los centros primero.
- **Siguiente intento.** Probá levantar una fila con más parejas. Al leer desde el extremo que deja al próximo pivote después del tramo, reuní cada pareja al ver su primer miembro en la fila posterior expandida. Para cada prefijo el adelanto es la suma de los pesos de los compañeros aún no vistos. Alcanza si queda dentro de la ventana. Falta elegir simultáneamente los órdenes cuando los intervalos de dos parejas se cruzan. Mirá el §4 de la construcción hacia atrás antes de prescribirlos. Para las reglas con extremos leé [el límite de tres parejas](TRES_PAREJAS_LIMITE.md).

Para pesos individuales muy separados usá [DOS_RAYOS](DOS_RAYOS.md). Con ternas también está [TRES_PAREJAS](TRES_PAREJAS.md), que permite repetir pesos. Para una recta de centros con a lo sumo tres exteriores por otra recta, [RESERVAS_CENTROS](RESERVAS_CENTROS.md) da la cota $4p+12$ y [LINEAL_HUECOS](LINEAL_HUECOS.md) la cota lineal asintótica según el máximo de rayos no unitarios.

## Intercalar marcas o reservar posiciones

El [balance por recta](INTERCALAR_MARCAS.md) permite pagar las correcciones con órdenes distintos. Para $r$ marcas, $n$ ordinarios de peso $w$, $K$ máximo de ordinarios en una recta y $e$ cantidad de rectas sin marcas, se tienen las condiciones asintóticas $rK^3=o(n)$ y $nrK^2=o(e)$. Basta $rK^4=o(n)$. En una recta con al menos dos marcas se permiten pesos libres. En las demás rige la condición de [INTERCALAR_POR_RECTA](INTERCALAR_POR_RECTA.md). El caso de cuatro marcas y $K=o(n^{1/4})$ es automático.

Con rectas de hasta tres puntos y pesos marcados mayores que $w$, escribí $B$ para el mínimo y $D$ para la amplitud tras dividir por $w$. Las notas siguientes se prueban a mano.

- [DOS_MARCAS_POR_POSICION](DOS_MARCAS_POR_POSICION.md) para múltiplos, [RESIDUO_COMUN_LIBRE](RESIDUO_COMUN_LIBRE.md) para restos iguales y [BLOQUES_SEPARADOS](BLOQUES_SEPARADOS.md) para pesos distantes al menos una unidad. Estas tres permiten todas las ternas.
- Sin esas condiciones aritméticas, estudiá [BLOQUES_MOVILES](BLOQUES_MOVILES.md), [BLOQUES_INTERCALADOS](BLOQUES_INTERCALADOS.md) y [BLOQUES_TRES](BLOQUES_TRES.md). Usan cotas sobre $B,D,n$. La cantidad $k_i$ cuenta las ternas internas cuya primera marca es la de índice $i$. Se permiten tres por piso. Para cantidades mayores usá [PERFIL_BLOQUES](PERFIL_BLOQUES.md), [AMPLITUD_PAREJAS](AMPLITUD_PAREJAS.md) y [DESCENSOS_Y_PAUSAS](DESCENSOS_Y_PAUSAS.md). Queda una sucesión arbitraria de descensos. No impongas todas las parejas al principio. Ya falla con seis marcas.

## Una recta de pesos libres

Desde cierto número de exteriores de peso común hay una prueba con hasta tres exteriores por otra recta en [RECTA_TRES_ASINTOTICO](RECTA_TRES_ASINTOTICO.md). [RECTAS_LIBRES_ACOTADAS](RECTAS_LIBRES_ACOTADAS.md) permite cualquier cota fija en las rectas sin centro. [UNA_CUATERNA_POR_CENTRO](UNA_CUATERNA_POR_CENTRO.md) admite también centros con un rayo de cuatro exteriores y los demás de hasta dos. Los umbrales no son explícitos.

Con alturas mayores leé [BANDAS_BINOMIALES](BANDAS_BINOMIALES.md) y [PENULTIMO_NIVEL_FRECUENTE](PENULTIMO_NIVEL_FRECUENTE.md). Para una mezcla de tamaños usá [TRANSPORTE_ALTURAS](TRANSPORTE_ALTURAS.md), [PICOS_Y_PARES](PICOS_Y_PARES.md) y [SALTOS_DISPERSOS](SALTOS_DISPERSOS.md). Queda tratar los niveles raros sin una reserva grande de rectas libres o centros excepcionales.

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
