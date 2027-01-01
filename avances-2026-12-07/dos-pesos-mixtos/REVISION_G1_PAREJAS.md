# Auditoría independiente de los dos borradores de G1

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Leí OBSTRUCCION.md y CRITERIO.md. No consulté programas del autor. Revisé por separado las cuentas en papel, las definiciones del puente con T3 (§3), los Hechos 7 y 8 y la Proposición 5 (§6). El ejemplo de siete puntos de §4 salió de una búsqueda propia y se verifica abajo a mano.

## 1. El ejemplo de nueve puntos

La prueba de OBSTRUCCION.md es válida para la pila de un lado. No presupone que Z provenga de partir B. La lista de ternas no repite parejas. Con z eliminado, los únicos cierres son 03 en 6 y 14, 35, 02 en 8. Los tamaños de los servidores de la pila original son los indicados. En particular, el corte 3 de la palabra de 5 usa 012 bajo 125. Los cortes 2, 3 y 5 de B usan respectivamente 14 bajo 25, 125 bajo 146 y 01235 bajo 13456.

Hay seis posiciones posibles de [56].

- En la primera falla el corte 1 de B porque 5 supera a 2.
- En las posiciones 3, 4 y 6 el corte anterior de B contiene 5. No puede quedar bajo un conjunto de letras a lo sumo 4.
- En la posición 5, Z antes de la pareja debe tener 0123. Insertar 7 antes de [14] exige 146 bajo las tres primeras letras. Después exige 14 bajo las dos primeras. Ambos casos fallan.
- En la posición 2 resulta Z₁ = 2 y Z₃ = 256. Si 7 sigue a [35], 256 no está bajo 146. En el otro caso Z₄ debe estar bajo 1467, lo que obliga a incluir 0 o 1. Entonces Z₅ tiene por lo menos dos letras menores que 3 y no está sobre 13456.

La reparación final funciona. Los cortes 1, 3, 4, 5, 6 y 7 de Z usan en A' los tamaños 1, 4, 4, 6, 6 y 8. B pasa a Z por el caso de la pareja con el centro anterior del Hecho 8.

La obstrucción concierne a toda pila dada en el sentido de la Proposición 5. No refuta la existencia de una pila conservando solo el pasado. Tampoco refuta G1. El fallo bilateral de esta pila está en el paso de B a A, en el corte 5. Ahí 13456 no está bajo 012356, pues tiene tres letras de rótulo al menos 4 y 012356 tiene dos. Falta el corte 6 en A.

## 2. Hipótesis que falta en CRITERIO.md

La construcción y la demostración son correctas con la hipótesis de G1. Hay que decir explícitamente que z tiene grado uno. También conviene decir que el sistema es de ternas, que los dos tipos son de un lado y de dominancia, y que q cuenta letras antes de z. Se incluyen las fronteras vacía y total.

Si no se exige grado uno, sean 014 y 234 las ternas en seis puntos con a = 2, b = 3, z = 4 y c = 5. Sin z sirve el orden creciente hasta B = 012 y A = 0123. La construcción formal arroja Z = 0 1 [23]. Pasaría todos los controles de prefijos con q = 4, pues sus prefijos son prefijos de A. Pero la palabra de z también exige [01], de modo que Z no es una disposición. Hecho 8 no se aplica.

## 3. Decisión por fronteras

Con grado uno, a es suelta en B. Las orientaciones de parejas distintas producen cambios en cortes distintos. El caso de Hecho 8 con pareja que incluye al centro anterior permite toda orientación. La construcción de hilos del Hecho 7 se aplica a las transiciones a partir de c porque z sigue siendo suelta en cada una de esas palabras. Cada frontera de A puede iniciar el hilo. Los centros posteriores tienen servidores por la pila original.

Para q mayor que j se prueban los tamaños j y j+1 sin z. Para q menor que j ambos tamaños incluyen z, incluso si q = j−1. El borrador contempla correctamente este último caso a mano. Se puede simplificar usando L_j para todo q menor que j. Entonces cada L_j falso fuerza q ≥ j. Si q = j los dos candidatos son V_j y V_j unido a z. Solo este caso requiere comprobación aparte.

Las cotas de ambos indicadores dejan un intervalo y cada frontera de ese intervalo requiere a lo sumo una nueva prueba. Es correcto contar linealmente las comparaciones de dominancia. No se infiere tiempo total lineal sin especificar la representación de los conjuntos.

## 4. La condición simple es suficiente y puede fallar cuando el criterio exacto acepta

La condición final de CRITERIO.md es correcta. En cada corte interior nuevo conviene la letra menor para (i) y la mayor para (ii). La Proposición 5 puede usar la lista partida para construir el paso a A' sin modificar B en la pila.

Por ejemplo, tómense 124, 045 y 346 en siete puntos, con a = 0, b = 4, z = 5 y c = 6. Hasta 3 se usa el orden creciente. Sin z sirven B = 0 [12] 3 y A = 0 [34] 1 2. Los cortes 1, 2 y 3 de la palabra de 3 usan 1, 3 y 3 en B. Los cortes 1, 3 y 4 de B usan 1, 3 y 5 en A. Para partir [12] se pide V₂, que falta, o 034 bajo 024, que falla.

Sin embargo Z = [04] 1 2 3 y A' = 0 [34] 5 1 2 sirven. Los cortes 1, 3 y 4 de B usan 2, 4 y 5 en Z. Los cortes 2, 3, 4 y 5 de Z usan 3, 3, 4 y 5 en A'. No hace falta esta condición simple para la construcción exacta.

## 5. Antecedentes

El puente, §8, ya muestra que una pila de un prefijo puede carecer de extensión al punto siguiente con las ternas 015 y 235. El ejemplo de nueve puntos exige un problema distinto, reinsertar un punto intermedio conservando las palabras posteriores salvo por él. En el §6 de ese mismo puente la Proposición 5 advierte la dificultad de los cortes al partir parejas. REPLICAR_PILAS, §4, considera la apertura independiente de parejas para pesos fijos y cita TEOREMA_CONOS, §2, en Fano. Conviene citar ese antecedente para la condición simple.
