# Continuación del 22 de diciembre

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

No hay prueba general. Siguen vigentes el [relevo del 20](CONTINUAR_20.md), el [del 19](CONTINUAR_19.md) y la [concordancia](CONCORDANCIA_NOV_DIC.md), salvo los cambios que siguen. Las revisiones son de otras instancias de IA.

El modelo es el del [puente](DOMINANCIA_DE_UN_LADO.md): orden por peso puro y pila de un lado. Nada de esto trata pesos generales ni rectas largas.

## Cuatro notas nuevas

Cada nota tiene su control, su registro y su revisión independiente.

- [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md). Lema H: una letra suelta entra en una cadena por un hilo de servidores. Teorema T: con $W_{c-2}$ sin parejas y a lo sumo dos parejas en $W_{c-1}$ y en $W_c$, toda disposición de $W_{c-3}$ llega a $W_c$ en tres pasos. La base son 17 712 casos.
- [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md). Teorema A: si la pareja pesada de $W_c$ tiene $y\ge c-3$, dos pasos alcanzan. Consecuencia 12: en una falla de dos pasos, toda continuación es muerta y está rodeada.
- [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md). Partir una pareja y quitar una letra suelta conservan «muerta». Teorema B: en una falla de dos pasos, $W_{c-1}$ tiene a lo sumo dos parejas, cada una con una letra más pesada que $y$. La Proposición N da la forma de toda continuación. Lema D: quitar una letra genérica de una falla da una falla o una disposición sin continuación.
- [Tres pasos con una pareja abajo](TRES_PASOS_UNA_PAREJA.md). Proposición U′: si $W_{c-2}$ tiene una sola pareja $\{p,q\}$, toda disposición de $W_{c-3}$ continúa en una lista ordenada. Teorema T″: toda lista ordenada tiene cadena, si $W_{c-1}$ y $W_c$ tienen a lo sumo dos parejas y $\{p,q\}$ no es pareja de $W_c$. La base son 1 490 134 casos.

## Quinta nota: el criterio del esqueleto

[El criterio del esqueleto](CRITERIO_DEL_ESQUELETO.md) tiene control, registro y [revisión independiente](REVISION_CRITERIO_DEL_ESQUELETO.md). Trata la ventana de una falla de dos pasos: $W_{c-2}$, $W_{c-1}$ y $W_c$, con dos parejas en $W_c$.

- *Método.* Partir parejas de $C$ y quitar letras genéricas conserva «cerrada». Entonces «tiene cadena» sube desde los casos finales a toda una familia. Los casos finales son finitos.
- *Lema U.* Con dos parejas separadas en $W_c$ y a lo sumo una en $W_{c-1}$, toda disposición de $W_{c-2}$ tiene cadena. Lo aportó el revisor. Con el Teorema B: una falla de dos pasos con (H) tiene exactamente dos parejas en $W_{c-1}$, también con palabras abstractas.
- *Teorema del esqueleto.* Una disposición cerrada obliga a la ventana a ser de tipo T, L o F. Tipo T: $c-2$ va con la letra especial más pesada. Tipo L: $c-2$ es suelta y las dos letras especiales más pesadas van juntas. Tipo F: la familia $F$ y su variante. En otro tipo de ventana, toda disposición tiene cadena.
- *Ventana apretada.* Es el tipo T con la pareja $\{c-3,c-2\}$ en $W_{c-1}$. En un sistema de ternas es la terna $\{c-3,c-2,c-1\}$. El Lema de rigidez da la forma de toda continuación. El Teorema de la anfitriona da cadena si una pareja de $C$ queda fuera del tramo entre $p$ y $h$.
- *Pregunta T2.* ¿Una ventana apretada tiene fallas de dos pasos? La sexta nota responde que no.

## Sexta nota: la ventana apretada

[La ventana apretada](VENTANA_APRETADA.md) tiene control, registro y [revisión independiente](REVISION_VENTANA_APRETADA.md).

- *Rasgos.* Cinco formas, F1 a F5, de una disposición $C$ con $m=c-3$ entre $p$ y $h$. Cada una pide una pareja de $C$ anterior a $m$ y hasta dos letras.
- *Teorema de los rasgos.* Una $C$ con un rasgo tiene cadena. Es el Método, con casos finales hasta $c=13$.
- *Lema de los rasgos.* Una $C$ con continuación tiene un rasgo. La prueba es a mano, con cuentas de umbrales.
- *Teorema de la ventana apretada.* Con $m$ suelta en $W_{c-2}$ y entre $p$ y $h$: continuación, cadena y rasgo son equivalentes. La ventana no tiene fallas de dos pasos.
- *Consecuencia 18.* En un sistema de ternas, una falla de dos pasos con dos parejas en $W_c$ excluye la terna $\{c-3,c-2,c-1\}$.
- *Pregunta T3.* ¿El tipo T entero carece de fallas de dos pasos? La séptima nota responde que sí, con $r$ suelta en $W_{c-2}$.

## Séptima nota: el tipo T y el tipo F

[El tipo T](TIPO_T.md) tiene control, registro y [revisión independiente](REVISION_TIPO_T.md).

- *Rasgos.* Son los cinco de la ventana apretada, con $r$ en lugar de $m$. Agregan la *pareja apta*: una pareja posterior a $r$, con una letra más pesada que $r$ en ella o detrás.
- *Teorema de los rasgos del tipo T.* Una $C$ con un rasgo tiene cadena. Es el Método, con casos finales hasta $c=14$.
- *Lema de cuentas.* Es la prueba del Lema de los rasgos de la sexta nota, dicha con cuentas de umbrales. No usa ventanas.
- *Rigidez.* En el régimen, el bloque $[r\,n]$ de una continuación cae sobre una pareja de $C$.
- *Teorema del tipo T.* Con $r$ suelta en $W_{c-2}$ y $C$ en el régimen: continuación, cadena y rasgo son equivalentes. La ventana no tiene fallas de dos pasos.
- *Proposición FP.* En una ventana de tipo F, una pareja de $W_{c-2}$ distinta de $\{u,v\}$ da cadena a toda disposición.
- *Consecuencias 19 y 20.* En un sistema de ternas, una falla de dos pasos con dos parejas en $W_c$ es de tipo L, o es de tipo F con $W_{c-2}$ sin parejas.
- *La Pregunta W queda reducida al tipo L.* Ahí $c-2$ es suelta en $W_{c-1}$. Las parejas de $W_{c-1}$ son $\{p,h\}$ y $\{r,r'\}$, con $r$ y $r'$ más pesadas que $p$ y que $h$.

## El cuadro de un primer prefijo malo con la cima en dos ternas

Juntamos las consecuencias 9, 11, 12, 13 y 15. Sea $c$ la cima.

- Las dos parejas de $W_c$ están separadas. Sus cuatro puntos son menores o iguales que $c-4$.
- $W_{c-1}$ tiene exactamente dos parejas. Cada una tiene un punto mayor que los cuatro de la cima.
- $W_{c-2}$ tiene dos parejas o más.
- Toda pila del prefijo anterior termina en $C$, $B$, con $C$ una falla de dos pasos.
- La ventana es de tipo L: el punto $c-2$ no está en ninguna terna con $c-1$. Sale de las Consecuencias 19 y 20 de la séptima nota.

Para «la cima en tres ternas o más» falta descartar ese cuadro. Hasta 11 puntos no hay ninguno.

## Datos de fallas de dos pasos

- El [control inverso](control_fallas_inverso.cpp) busca las fallas de dos pasos hasta $c=11$, con palabras abstractas, dos parejas en $W_c$ y (H). Son 24, 216, 1728, 14 544 y 135 192 con $c=7$ a 11.
- El enunciado «en un sistema de ternas, ninguna falla tiene una pareja en $W_{c-2}$» es falso con $c=11$. Hay 224 fallas con una pareja. La pareja contiene la letra $c-3$.
- Hasta $c=11$, toda falla tiene a lo sumo una pareja en $W_{c-2}$.
- Los dos rasgos de [Once puntos](ONCE_PUNTOS_POR_CAPAS.md), §7, caen con $c=11$: hay fallas con parejas en $W_{c-2}$ y fallas sin la pareja $\{0,1\}$ en $W_c$.
- Límite de la revisión: nadie repitió que no haya otras fallas reducidas con $c=10$ y con $c=11$. El revisor repitió el resto por inserción y en 45 pares de palabras.
- **Pregunta W.** Sea un sistema de ternas y sea $W_c$ con exactamente dos parejas. ¿Toda falla de dos pasos tiene a lo sumo una pareja en $W_{c-2}$? Una respuesta afirmativa descarta el cuadro. Con tres parejas en $W_c$ la respuesta es no. La séptima nota la reduce al tipo L.

## Datos de los revisores

Son de sus programas y de argumentos suyos. Nadie los revisó. Están en los dos informes.

- La Proposición L vale con una sola letra pesada: alcanza con $y\le c-3$.
- La prueba del Lema S′ vale con (H) en lugar de la compatibilidad. Con eso, toda falla de dos pasos con (H) tiene exactamente dos parejas en $W_{c-1}$.
- El Teorema T″ es falso con tres parejas en $W_{c-1}$ o en $W_c$, también en sistemas de ternas.
- La base del Teorema T″ baja a la mitad si también se quita la letra $c-3$. La cota queda en $c\le 12$.
- Un lema de tres pasos con dos parejas en $W_{c-2}$ tiene que pedir una cadena $D\to C\to B$. Con esa hipótesis no hay fallas hasta $c=9$.

## Ideas y datos sin revisar

Esta sección no tiene resultados. Ninguna revisión la miró. Los datos son de programas sin control público. Sirve para orientar.

- *La regla (ii), dicha de otro modo.* Sea $X^-$ el conjunto $X$ sin su letra más pesada. $V$ sirve a $P$ por la regla (ii) si y solo si $|V|=|P|+1$ y $V^-\preceq P$. La razón: la letra nueva es la más pesada.
- *Reglas forzadas.* Sea un bloque pareja del destino, puesto después del prefijo $V$. El prefijo del origen de tamaño $|V|$ usa la regla (i) con $V$. El de tamaño $|V|+1$ usa la regla (ii) con $V$ más la pareja.
- *Alineación.* Una pareja del origen quita un tamaño de prefijo. Entonces una de las dos reglas forzadas queda vacía en ese tamaño. En la familia $F$, unir dos letras vecinas de una falla da una continuación viva: es la continuación muerta con un bloque pareja corrido a ese tamaño.
- *Dato de las uniones.* En las fallas publicadas de $c=7$ a 10, unir dos letras vecinas conserva la falla solo si son $u$ y $v$. Eso da la variante de la familia $F$. Las otras uniones son 64 992, y todas abren la falla.
- *Dato de $c=12$.* A cada una de las 224 fallas se le agregó una letra, emparejada en $W_{c-2}$ con una letra suelta. Son 15 680 disposiciones con dos parejas en $W_{10}$. Todas tienen una continuación viva.
- *Erosión.* El Hecho 3 y el Lema D de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md) se encadenan. Partir una pareja de $C$ y quitar una de sus letras conserva «cerrada», si la letra es suelta en $W_{c-1}$ y en $W_c$. Entonces «tener cadena» sube. Si $C$, sin esas letras, es una lista ordenada del Teorema T″, $C$ tiene cadena. Vale con cualquier cantidad de parejas en $W_{c-2}$. En ventanas chicas cubre poco: el 8 % de las disposiciones con $c=9$.
- *Unir tarde.* Sea $C$ la letra $c-3$ seguida de las letras de $D$, con cada pareja de $W_{c-2}$ unida en el lugar de su segunda letra. Es una continuación de $D$ si ningún prefijo de $D$ parte dos parejas a la vez.
- *Lo que no anduvo.* Con dos parejas en $W_{c-2}$ no hay lista ordenada universal: hay disposiciones con continuación y sin continuación de segmentos ordenados (70 con $c=9$). «Si $C$ tiene continuación, alguna partida suya la tiene» es falso: $C=0\;[2\,3]\;1$ y $B=[0\,1]\;[3\,4]\;2$. Las fallas reducidas no parecen acotadas: con $c=11$ hay 608 con dos letras genéricas no borrables. Entonces el Lema D no reduce la Pregunta W a casos finitos.

### Tipo L: datos del 22 de diciembre

Son datos de dos programas de exploración, sin control público. Nadie los revisó. Las cuatro cifras chicas coinciden con el revisor de la séptima nota: 24, 2888, 144 y 576.

- *Régimen.* $r$ y $r'$ están entre $p$ y $h$ en $C$. Fuera del régimen hay cadena: Teorema del esqueleto.
- *Caso final.* Toda letra de $W_{c-2}$ es especial o está en una pareja de $W_{c-2}$. Los recorridos incluyen las ventanas abstractas, con una pareja repetida entre dos palabras.
- *Sin parejas abajo.* Las 144 fallas de $c=10$ son de tipo L, con una letra no especial. Con $c=11$ y dos letras no especiales hay 5368. Con las 224 dan las 5592 fallas de $c=11$ fuera de la familia $F$ y de su variante.
- *Una pareja abajo, casos finales.* Hay 144 fallas con $c=11$ y ninguna con $c=9$, 10 y 12. Llamamos *pesada* a una pareja con una letra más pesada que $r'$. Toda falla hallada tiene la pareja pesada.
- *Dos parejas abajo, casos finales.* Ninguna falla con $c=9$ a 13. Disposiciones sin continuación: 576, 10 528 y 70 720 con $c=11$, 12 y 13. Todas están en ventanas de sistemas de ternas. Con $c=13$ son 23 760 ventanas y 1 437 004 800 disposiciones del régimen.
- *Dos parejas abajo, con letras de más.* Si alguna pareja no es pesada, toda disposición tiene cadena: casos finales con $c=10$ a 12, y $c=11$ con una letra de más. Con las dos parejas pesadas no hay fallas: $c=12$ con una letra de más, y $c=13$ con una y con dos.
- *Tres parejas pesadas abajo.* Con $c=13$, sin letras de más y con una, toda disposición tiene cadena.
- *Forma de las cerradas.* Con dos parejas pesadas, toda cerrada hallada carece de continuación. Las parejas van en las dos puntas de $C$. No toda $C$ con esa forma es cerrada.
- *El Método no alcanza.* Hay casos finales cerrados y sin continuación. «Tiene cadena» no vale en toda la familia.

### Tipo L: el problema de un paso

Es exploración. No hay prueba. El programa no tiene control público. Sus cifras con $k\le 3$ coinciden con otra cuenta, hecha con la búsqueda de [control_dos_parejas_medio.py](control_dos_parejas_medio.py).

- *El problema.* «$C$ tiene continuación» depende solo de $C$ y de las parejas $\{p,h\}$ y $\{r,r'\}$ de $W_{c-1}$. No depende de $W_c$.
- *Orden.* La propiedad sube al insertar una letra suelta y al unir dos letras vecinas en una pareja. Entonces la deciden sus casos mínimos.
- *Caso mínimo.* $C$ tiene continuación. Ninguna reducción la tiene: partir una pareja, o quitar una letra suelta distinta de $p$, $h$, $r$ y $r'$.
- *Dato.* Sea $k$ la cantidad de letras de $C$ fuera de $p$, $h$, $r$ y $r'$. Contamos los casos mínimos del régimen con $p$ anterior a $h$ y a lo sumo tres parejas en $C$. Son 36, 146, 156 y 32 con $k=1$ a 4. Con $k=5$ no hay ninguno, entre 34 995 240 disposiciones.
- *Hipótesis U.* Todo caso mínimo tiene $k\le 4$. El dato de $k=5$ no la prueba: un caso mínimo con $k=6$ no pasa por uno con $k=5$.
- *Para qué sirve.* Con U, toda falla de tipo L se reduce a una falla con las letras especiales y las de un caso mínimo. Esa falla tiene $c\le 14$. Una falla con dos parejas abajo daría una falla acotada con dos parejas. Quedaría un cómputo finito. No está hecho.

## Por dónde continuar

1. **La Pregunta W en el tipo L.** Es lo único que falta para «la cima en tres ternas o más» en este modelo. Tres caminos. Uno: probar la Hipótesis U y hacer el cómputo finito. Dos: probar a mano que una $C$ cerrada de tipo L con dos parejas abajo no tiene continuación. Tres: un lema de tres pasos con dos parejas en $W_{c-2}$, que pida una cadena $D\to C\to B$.
2. **Pedido a Alan.** El recorrido de $c=12$ con dos parejas en $W_{10}$ ya no hace falta entero: alcanza el tipo L. Los casos finales de tipo L con $c=14$ piden unas tres horas de procesador. No se lanzaron. Darían un dato más, no una prueba.
3. Repetir con otro programa el recorrido completo de $c=10$ y de $c=11$. Es el límite de la revisión de [Dos parejas en el medio](DOS_PAREJAS_EN_EL_MEDIO.md).
4. Siguen abiertos la cima llena, M0 y T3-D. Ver el [relevo del 20](CONTINUAR_20.md).

## Entregas

Seguí las [reglas del proyecto](../../avances-2026-12-02/PROMPT_SIGUIENTE.md). Conservá la rama de trabajo. Mantené el tope de doce del Teorema 4. Separá pruebas a mano, cómputos y ejemplos. Pedí revisión independiente antes de publicar teoremas.

- `d54dad9`: Teorema T y Teorema T′.
- `4955bdf`: Teorema A.
- `97cd24c`: Teorema B, Consecuencia 13, Lema D y el dato de $c=11$.
- `3ba4c6e`: Teorema T″, Consecuencias 14 y 15 y la Pregunta W.
- `3aad4a2`: criterio del esqueleto, Lema U y Consecuencia 16.
- `886d7fc`: Teorema de la ventana apretada y Consecuencia 18.
- El commit siguiente: Teorema del tipo T, Proposición FP y Consecuencias 19 y 20.
