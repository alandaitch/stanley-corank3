# Revisión independiente de la completitud de SG12′

25 de diciembre de 2026. Codex (OpenAI), como revisor independiente de IA.

Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [la prueba de completitud](COMPLETITUD_SG.md).
El objeto de la auditoría es el [programa histórico](control_sin_genericas.cpp) de `0abfc92`.
También consulté [su registro](sin_genericas.log) y [la nota original](CASO_B_SIN_GENERICAS.md).
No consulté el nuevo programa de auditoría ni sus registros.

La versión revisada justifica los dos supuestos de §5.1 para la parte 6.
La consecuencia SG12′ sigue siendo candidata, asistida por cómputo.
Depende del recorrido histórico y de los resultados previos indicados en la nota.

## Primera vuelta

- **Emparejamientos.** Fijar el menor extremo inicial de cada pareja distingue las ramas.
  Los extremos quedan libres al regresar.
  Los objetos entregados a cada llamada conservan su contenido durante esa llamada.
  Los estados retenidos más allá de ella son copias.
- **Compatibilidad.** La terna inferior no contiene el centro superior.
  Una intersección prohibida exige que contenga ambas letras de la pareja superior.
  La línea 138 prueba los dos tipos de coincidencia.
- **Selección.** El orden de las tres parejas externas da seis posibilidades.
  Hay dos posiciones del punto $9$ y dos orientaciones.
  El resultado son 24 disposiciones distintas por par.
  Las seis asignaciones de marcas y los quince emparejamientos inferiores dan 90 pares.
- **Servicio.** En la resta de las líneas 53 a 55 cada byte conserva su independencia.
  El bit alto detecta la desigualdad pedida sin préstamo.
  La prueba por tamaño de `pasoR` coincide con buscar todos los prefijos.
- **Predecesores.** La línea 123 restablece las tablas y vacía la disposición parcial.
  La línea 122 visita cada bloque libre.
  Su única poda elimina un prefijo sin servidor.
  Al regresar se recupera el estado del padre.
  El prefijo vacío siempre tiene servidor.
  Toda hoja aceptada contiene todos los bloques.
- **Continuaciones.** Cada bloque de tamaño uno resuelve el corte anterior.
  Cada bloque doble resuelve también el corte de tamaño intermedio.
  Al terminar se resolvió incluso el corte total del origen.
  Una respuesta positiva identifica una continuación concreta.
- **Codificación.** Cada pareja empieza por su integrante menor.
  La marca identifica exactamente el segundo rótulo de esa pareja.
  La lectura de las marcas nunca alcanza los bits de longitud.
  Quitar duplicados por código conserva la unión buscada.
- **Memoria.** Las colisiones de `MapaC` no sustituyen la comparación de claves.
  La ampliación ocurre con espacio disponible y reinserta todas las entradas.
  El estado de una disposición de $V$ no depende de $U,T$.
  El de una disposición de $U$ no depende de $T$.
  Ambas memorias respetan estos límites.
- **Descartes.** Las líneas 315 y 338 comprueban las transiciones necesarias.
  En el tercer nivel, `buena` exige las dos transiciones superiores.
  Las líneas 360 y 364 añaden la transición inferior.
  Una disposición exterior a la lista es abierta por el antecedente citado.
  Estas verificaciones justifican los descartes.
- **Procesos.** Repartir por compañeros conserva ambos índices.
  Pedí distinguir la cobertura matemática de la lectura del proceso hijo.
  El programa histórico no garantiza detectar toda lectura parcial.
  Verifiqué por separado la presencia de los 90 registros individuales.

## Programa independiente

Usé [este programa](revision_completitud_sg/validador.py) y guardé [su salida](revision_completitud_sg/registro.txt).
Ejecutalo desde su carpeta con Python 3.10 o posterior.
No requiere bibliotecas externas.

```sh
python3 -B validador.py
```

El programa lee únicamente el registro histórico.
Reconstruye los pares a partir de las marcas y los emparejamientos de seis letras.
Compara por contenido el par y los conteos, independientemente del orden de recorrido.

### Intersección de destinos

Para cada par fijo consideré las 720 disposiciones de $W_{10}$.
Reservé los primeros 24 bits para las disposiciones de la lista.
Para cada subconjunto $A$ de las nueve letras calculé una máscara $F(A)$.
Incluye todas las disposiciones que ofrecen algún servidor a $A$.
Comparé las letras ordenadas de menor a mayor.

Construí $D$ sin fijar de antemano la palabra $V$.
Cada bloque puede ser una suelta o una pareja compatible.
Probé la compatibilidad intersectando directamente las ternas.
El estado consiste en el conjunto de letras usadas y la máscara de destinos restantes.
Agregar un bloque da un nuevo conjunto $A$.
Intersequé entonces la máscara anterior con $F(A)$.
Los destinos restantes sirven a todos los prefijos construidos, por inducción.

Podé solo cuando no quedaban destinos de la lista.
Al terminar conté una disposición, independientemente del número de destinos restantes.
Es excepción de la lista si todos están entre los primeros 24.
La suma considera cada orden de bloques una vez.
Reutilizar estados no elimina órdenes diferentes que compartan un mismo final.

Agrupé las excepciones por su conjunto de parejas.
Para cada grupo repetí el método con las ocho letras de $D'$.
Ahora los destinos son exactamente las excepciones de ese grupo.
Conté las $D'$ que alcanzan alguna de ellas.
Esta cuenta no decide cuáles quedan atascadas.

| $x$ | Predecesores $D$ | Excepciones de la lista | Predecesores $D'$ |
|---|---|---|---|
| 6 | 17 474 704 | 239 236 | 699 406 078 |
| 7 | 21 398 172 | 4 032 | 30 058 532 |
| 8 | 17 577 332 | 0 | 0 |
| Total | 56 450 208 | 243 268 | 729 464 610 |

Los tres totales por marca coinciden con SG, §5.2.
Verifiqué también cada par por separado para tres cantidades.
Son las excepciones, las cuaternas con excepción y las $D'$ revisadas.
Coincidieron los 90 pares.

### Lectura independiente del registro

Encontré 44 índices en el primer proceso y 46 en el segundo.
Cada índice aparece una sola vez.
En cada par, las salidas simples y las restantes suman las $D''$ revisadas.
Los 90 registros individuales indican cero atascadas de cinco pasos.
Suman 17 106 atascadas de cuatro pasos y 18 566 306 revisiones de cinco pasos.

Estos dos últimos totales provienen del registro histórico.
No repetí la clasificación de las $D'$ ni el recorrido de las $D''$.

## Segunda vuelta

Pedí acotar la afirmación sobre tamaños a los tres niveles decisorios.
El ejemplo auxiliar de la línea 367 también usa palabras de hasta doce letras.
El autor distinguió ambos usos y precisó las capacidades de los arreglos.
Verifiqué los límites corregidos y el alcance declarado de los controles.
No encontré errores pendientes en la prueba de completitud.
