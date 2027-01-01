# Revisión independiente de la proyección del caso cruzado

25 de diciembre de 2026. Segunda instancia de Codex (OpenAI). Revisión por IA.
Ningún humano revisó este texto. No hay prueba general.

## 1. Dictamen y alcance

Revisé los argumentos de [Proyección del caso cruzado sobre dos parejas](PROYECCION_CRUZADA.md) y repetí sus recorridos con un [programa propio](revision_proyeccion_cruzada/independiente.cpp). El [registro](revision_proyeccion_cruzada/independiente.log) da las cifras. Conocía las cifras esperadas. No leí el código ni los registros del autor.

Coinciden las tablas. Con las precisiones del §2, no hallé una falla en las dos deducciones.

- **Caso B.** Toda cerrada exige $p=m$. La deducción vale sin U y no requiere un predecesor de la cerrada. Queda abierto el caso B con $p=m$.
- **Caso A.** Bajo la Hipótesis U con cota cuatro, toda disposición viva en la excepción tiene cadena de tres pasos. El argumento con la máxima emparejada vale sin U.
- **Primer prefijo malo.** Bajo U, si la cima $c$ cierra tres ternas y $c-1$ cierra una, la Consecuencia V deja A o B. En A, la pila hasta $c-2$ da la disposición viva en la excepción. La cadena desde $c-3$ contradice la elección del prefijo. En B, una continuación de dos pasos desde la última disposición de esa pila daría la misma contradicción. Por tanto esa disposición es cerrada y $p=m$. La pareja $\{p,n\}$ en $W_g$ da la terna $\{c-3,c-2,c-1\}$.

Tomé como antecedentes el [Lema H y su corolario](TRES_PASOS_DOS_PAREJAS.md), la [Consecuencia V](CASO_CRUZADO_TRES_TERNAS.md) y la [Consecuencia A4 hasta 12](CASO_CRUZADO_CASO_A.md). No repetí sus bases previas. Usé U en el sentido de [Paso por clases](PASO_POR_CLASES.md). No revisé su prueba candidata en esta tarea.

## 2. Observaciones y segunda lectura

1. El §4 pedía al principio $w=f$ para la afirmación sobre la pareja pesada. Hace falta **$m=w=f$**. Hay 108 cerradas básicas con $w=f<m$, repartidas en 12 de seis letras y 96 de siete. Por ejemplo, con $A=\{0,1\}$, $H=\{2,3\}$ y $q=(5,3,4,2)$, la disposición $[0\,1]\,5\,4\,[2\,3]$ es cerrada y $e=y$. También la comprobé sin poda. De los $6!$ órdenes de $B$, 204 sirven a $C$. Para cada uno probé los $5!$ órdenes de $E$. Ninguno da cadena.
2. En el §6, paso 1, importa detectar los orígenes sin continuación. En el paso 4, un descarte requiere exhibir una reducción con continuación. Son usos distintos del cálculo de vida.
3. En la segunda lectura comprobé que el §4 y su tabla ya exigían $m=w=f$, y que el §7 distinguía los usos de la vida. También confirmé la precisión sobre la conservación de la máxima. Si la disposición **original** es cerrada, conservar $q$ conserva su máxima. Las ampliaciones abiertas con máxima nueva del §3 de esta revisión dan ejemplos de originales abiertas con proyección cerrada que pierden la máxima.

## 3. Las proyecciones

Uso $m=c-3$, $n=c-2$, $g=c-1$ y las disposiciones $D,C,B,E$ de $W_m,W_n,W_g,W_c$. La ventana $q=(p,w,x,y)$ da las parejas $\{p,n\}$ en $B$ y $\{x,n\},\{y,g\},\{p,w\}$ en $E$. Las cuatro letras son distintas y $p>x,y$. En $C$ son sueltas $p,x$.

Partir una pareja del origen conserva todos sus prefijos. Al quitar una suelta ajena a las parejas posteriores, el corolario del Lema H permite levantar una cadena en sentido inverso. Esto prueba la herencia del cierre en las proyecciones usadas aquí. Invertir simultáneamente los órdenes de bloques conserva una transición. Al complementar ambos prefijos, el servicio del mismo tamaño pasa al de una letra adicional y recíprocamente. La desigualdad de Gale se invierte por resta de las cuentas de cada umbral.

Sobre $q$ sola hay ocho ventanas y 192 órdenes con ventana. Hallé 80 cerradas. Las 400 inserciones de una máxima nueva en esas 80 son abiertas. Si $m$ estuviera fuera de $q$, partir todas las parejas y conservar $q$ y $m$ contradiría este recuento y el Lema H. Luego $m=p$ o $m=w$.

Con $m=w$ conservé dos parejas cualesquiera y $q$. Para cada conjunto de cuatro extremos probé los tres emparejamientos. Exigí que cada letra fuera de $q$ estuviera emparejada.

| Letras | Órdenes con ventana | Cerradas | Cerradas con $x$ fuera del tramo estricto |
|---|---|---|---|
| 6 | 1 440 | 0 | 0 |
| 7 | 28 800 | 24 | 0 |
| 8 | 151 200 | 48 | 0 |

En B hay tres o más parejas. Dos quedan del mismo lado de $x$. Conservar esas dos contradice la última columna. Esto excluye $m=w$.

Para A fijé $a<b<e<f$, con $A=\{a,b\}$ y $H=\{e,f\}$. Conservé sus extremos y $q$. La tabla reparte las cerradas en tres columnas disjuntas. La última columna cuenta ampliaciones abiertas de esas cerradas.

| Letras | Órdenes con ventana | Cerradas | $m=p$ | $m=w$ suelta | $m=w=f$ | Inserciones de máxima |
|---|---|---|---|---|---|---|
| 6 | 2 880 | 24 | 24 | 0 | 0 | 120 |
| 7 | 67 200 | 392 | 384 | 0 | 8 | 2 352 |
| 8 | 403 200 | 1 888 | 1 872 | 16 | 0 | 13 216 |

Las 2 304 cerradas cumplen $\min(p,w,x,y)>b$. Las 16 con $m=w$ suelta cumplen $f<\min(x,y)$. En las ocho con $m=w=f$ vale $e<\min(x,y)$. Salvo inversión e intercambio de $x,y$, el orden de bloques es $A\ p\ x\ y\ H$. Probé colocar una suelta por fuera de $H$, con cada rango menor que la máxima. Las 56 ampliaciones son abiertas. Si en una cerrada original hubiera una letra de ese lado de $H$, sería una suelta ajena a $q$. Conservarla junto con la proyección básica daría una de esas ampliaciones.

## 4. La reducción en el caso A

**Máxima emparejada.** Solo queda $m=w=f$. Orienté $H$ al final. Una última suelta de $D$ sería menor que $e$ por la excepción. Para el prefijo de tamaño $m-1$ solo está disponible el servicio del mismo tamaño, pues $C$ carece de corte en $m$. Ese servicio exige que la letra omitida por $D$ sea al menos $e$. Luego el último bloque es una pareja $Q$ y sus dos letras son menores que $e$.

Al conservar $Q,a,b,e,p,x,y$ quedan a lo sumo ocho letras en $D$. Sean $u,v$ los extremos de $A$ en orden de aparición y $s\in Q\setminus A$. En el orden sin $Q$, reemplacé $u$ por $A$ y $e$ por $s$. Si $v$ estaba fuera de $Q$, reemplacé también $v$ por la otra letra de $Q$. Terminé con $H$. Antes de $u$ el prefijo se copia. Entre $u$ y $v$ se añade $v$ y, si ya apareció $e$, se cambia por $s<e$. Si $v$ precede a $Q$, desde $v$ hasta antes de $Q$ se mantiene el cambio y la letra adicional es la otra de $Q$. En ambos tramos la letra adicional pesa menos que la máxima. Es el servicio de una letra adicional. Si $v\in Q$ el segundo tramo es vacío. El total sirve al total. La disposición reducida es viva y A4 se aplica con $c'\le11$.

**Máxima suelta.** Minimizar primero la cima y después las parejas excluye toda partición viva y todo borrado vivo de una suelta ajena a $A,H,q$. Al olvidar la ventana, el primer paso admite las reducciones de U. Estas conservan la excepción, pues partir un bloque no destruye ninguna separación estricta entre bloques distintos. En el mínimo $D_0$, U da a lo sumo ocho letras.

Las particiones hechas para llegar a $D_0$ afectan parejas originales distintas. Se puede describir el orden final partiendo primero esas parejas y borrando después las sueltas. Esta descripción no necesita vida en los estados intermedios reordenados. Al reinsertar las letras borradas de $q$ en sus huecos de ese orden, el Lema H da vida para el primer paso. La compatibilidad se conserva porque solo faltan parejas originales y letras ajenas a las marcas. Una cadena subiría al original. Por minimalidad no pueden faltar letras ni quedar parejas partidas. Así el contraejemplo se obtiene insertando en $D_0$ a lo sumo tres sueltas de $q$. A4 obliga a $|D|\ge10$. Quedan $|D_0|=7,8$ y $|D|=10,11$.

## 5. Cómputo de la base

Generé directamente los bloques, con cualquier cantidad de parejas, evitando $A,H$ como parejas del origen. Exigí $a$ antes de $b$ y toda letra de $[e,f]$ estrictamente entre esos bloques. Busqué una reducción viva entre ambos órdenes de cada partición y todos los borrados permitidos. Al hallar una detuve esa búsqueda. Para el mínimo se requiere vida y ausencia de reducción viva.

| Letras | Orígenes en la excepción, orientados | Mínimos sin parejas | Con una pareja | Con dos o más |
|---|---|---|---|---|
| 7 | 50 448 | 8 | 148 | 0 |
| 8 | 1 109 628 | 0 | 32 | 0 |

El recuento permite prescindir del Corolario D1 como supuesto separado. Para cada núcleo elegí los rangos de las inserciones encima de $b$. Exigí que la ventana contuviera las inserciones y cumpliera el §3. La compañera de $m$ en $\{p,w\}$ debía ser suelta en $D$. Intercalé todas las inserciones entre bloques, también en las puntas, respetando la excepción. Agrupé ventanas con el mismo conjunto de letras protegidas al probar las reducciones. Protegí también las letras de $q$ que ya pertenecían al núcleo.

| $c$ | Orígenes | Pares antes de reducir | Pares restantes | Básica abierta | Con una suelta más | Pendientes |
|---|---|---|---|---|---|---|
| 13 | 1 707 456 | 11 755 536 | 4 350 516 | 4 349 652 | 864 | 0 |
| 14 | 858 960 | 5 960 160 | 1 915 968 | 1 915 968 | 0 | 0 |

Los conteos incluyen repeticiones por núcleo e inserciones. Los orígenes se cuentan una vez por intercalación con alguna ventana. Los pares multiplican por ventanas. Para cada par restante busqué una continuación con proyección básica abierta. Solo tras agotar esa búsqueda pasé a conservar una suelta más. En los 864 pares restantes bastó esa ampliación. El Lema H da los dos pasos finales desde la continuación completa.

## 6. Método y reproducción

El programa codifica los conjuntos por bits y compara las cantidades de letras por encima de cada umbral. Al agregar un bloque al destino, de tamaño acumulado $i$ a $j$, se deciden los prefijos del origen con tamaños en $[i,j)$. Solo los extremos del paso pueden servirlos. El recorrido de un paso guarda una respuesta por conjunto de letras ya colocado. El de dos pasos amplía $B$ bloque a bloque y prolonga $E$ hasta el primer servidor de cada nuevo prefijo de $B$. Un servidor de ese prefijo tiene tamaño a lo sumo igual al del siguiente prefijo de $B$. Por eso elegir el primero en cada orden de $E$ no borra posibilidades. El estado guarda los dos conjuntos ya colocados.

Las búsquedas positivas de vida para los núcleos y los descartes reconstruyen la continuación. Esas transiciones, las cadenas halladas en las proyecciones y cada $D\to C$ aceptada se verifican de nuevo comparando las listas ordenadas de los prefijos. El registro cuenta la condición (F6) a título de control. El programa decide todas las proyecciones sin podar por ella. Para la consulta de las cerradas básicas usa los cuatro extremos, la ventana y la secuencia de conjuntos de los bloques renumerados.

Desde la carpeta de esta nota, con Clang o GCC y comprobaciones activas, ejecutar

```sh
cd revision_proyeccion_cruzada
c++ -O3 -std=c++17 independiente.cpp -o independiente
./independiente
```

Las cifras son deterministas salvo el tiempo de procesador. El registro corresponde a una ejecución completa. Esta revisión cubre los argumentos y los recorridos indicados. No audita el código del autor ni prueba la Hipótesis U.
