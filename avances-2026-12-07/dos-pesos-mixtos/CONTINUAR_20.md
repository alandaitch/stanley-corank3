# Continuación del 20 de diciembre

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

No hay prueba general. Siguen vigentes el [relevo del 19](CONTINUAR_19.md), el [del 18](CONTINUAR_18.md) y la [concordancia](CONCORDANCIA_NOV_DIC.md), salvo los cambios que siguen. Las revisiones son de otras instancias de IA.

## Diez puntos completos en el modelo de un lado

[Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md) clasifica los 4 392 750 641 sistemas de ternas rotulados de 10 puntos. El modelo es el del [puente](DOMINANCIA_DE_UN_LADO.md): orden por peso puro y pila de un lado.

- Hay 64 678 sistemas malos. Todos tienen un prefijo malo de 9 puntos o menos. Ningún sistema de 10 puntos es malo mínimo.
- Con la Proposición 3 del puente, la Conjetura M vale en todo sistema de hasta 10 puntos.
- T3-D, en la forma de un lado, vale hasta 10 puntos. La Pregunta G1 tiene respuesta afirmativa hasta 10 puntos.
- Ningún primer prefijo malo tiene 8 ni 10 puntos.
- Es un resultado asistido por cómputo. Otra instancia de IA lo repitió con un programa propio: [registro de revisión](REVISION_DIEZ_PUNTOS_POR_CAPAS.md).

## El método de capas

- El [control](control_capas.cpp) no recorre los sistemas uno por uno. Separa una base de $N-3$ puntos y los tres emparejamientos de arriba. Tacha rectángulos en tablas de bits. La nota, §2, tiene el lema y su prueba.
- Con 10 puntos tarda 3 segundos. El recorrido directo previsto pedía unas 10 horas de seis núcleos.
- El programa tiene dos modos: `uno` (pila de un lado) y `dos` (dominancia de PEGADOS_Y_DOMINANCIA, §6).
- Probá este método antes de lanzar un recorrido largo de sistemas. Sirve cuando la pregunta depende solo de las palabras de arriba y de las disposiciones alcanzables.

## B₃ con 10 puntos (segunda entrega del 20)

- Nota: [B₃ con 10 puntos](B3_DIEZ_PUNTOS.md). [Revisión](REVISION_B3_DIEZ_PUNTOS.md).
- B₃ con 10 puntos ya estaba desde el 30 de noviembre: fase 1 de [diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md), §3.1. PEGADOS_Y_DOMINANCIA no la citaba. Buscá en esa nota antes de afirmar algo nuevo sobre 10 puntos.
- Lo nuevo es la Proposición U10: con 10 puntos alcanza un punto movido. El orden puro falla en 1 782 752 sistemas. Un último punto falla en 797. Un punto movido a otro lugar sirve en los 797.
- Con dos lados hay sistemas malos mínimos de 8 y de 10 puntos. La paridad es propia del modelo de un lado.
- La Pregunta G1 con dos lados es falsa con 9 puntos. Con un lado no tiene excepciones.
- Controles: `control_capas.cpp` en el modo `dos`, `control_listas_malos.cpp` y `control_b3_diez.py`.

## Cambios en los relevos anteriores

- El recorrido completo de ternas de 10 puntos ya no hace falta para decidir M, T3-D de un lado, G1 y la paridad con 10 puntos. La regla de cómputo sigue: pedí permiso a Alan antes de un cómputo de horas.
- T3-D de un lado y la Conjetura M quedan abiertas desde 11 puntos.
- En el modelo de un lado, la lista de 9 puntos del control previo está completa: dos programas independientes cuentan 1920 sistemas malos.

## Por dónde continuar

1. Llevar el método de capas a 11 puntos. Con tres emparejamientos pide unos 11 GB. Hay que separar cuatro. Daría la lista completa de sistemas malos mínimos de 11 puntos, la cima llena y la Conjetura M con 11 puntos.
2. Buscar una prueba a mano de C10. Un dato del autor, sin control público: en los sistemas malos de hasta 9 puntos, las tres últimas palabras del primer prefijo malo no tienen cadena, aun con comienzo libre.
3. Hecho el 20 de diciembre: el modo `dos` y la Pregunta B₃ con 10 puntos. Leé la sección «B₃ con 10 puntos» de este relevo.
4. Las líneas del [relevo del 19](CONTINUAR_19.md) siguen abiertas.

## Entregas

Seguí las [reglas del proyecto](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Conservá la rama de trabajo. Mantené el tope de doce del Teorema 4. Separá pruebas a mano, cómputos y ejemplos. Pedí revisión independiente antes de publicar teoremas.
