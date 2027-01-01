# Revisión independiente de Dos rectas pesadas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta a mano

Revisé [Dos rectas pesadas](DOS_RECTAS_PESADAS.md) y las definiciones de [Resultado](../../RESULTADO.md), §§2, 4 y 8.
La Conjetura A permite elegir ambos órdenes y exige una dirección fija de la pila.
La obstrucción afecta exactamente ese pedido.

**Ventanas.**
Para el centro siguiente de peso uno, la masa total de las clases baja uno.
La pertenencia de cada esquina de la escalera siguiente exige una ventana de longitud uno.
El extremo inferior de la ventana es el corte correspondiente de la escalera siguiente.
Cuando hay $q+1$ clases siguientes de masa al menos dos, las ventanas son disjuntas.
Cada una consume un corte distinto.
Hay como máximo $q$ cortes anteriores, por los $q+1$ rayos del plano.
Así las ventanas se corresponden en orden con todos esos cortes.
Los prefijos vacíos tienen diferencia cero y los completos tienen diferencia uno.
Las diferencias de prefijos en todas las posiciones pertenecen a $\{0,1\}$.
Por sustracción, las diferencias de masas individuales pertenecen a $\{-1,0,1\}$.

**Recuperación del centro liviano.**
Con todos los pesados presentes, la recta por el cruce aporta el valor pesado uno.
Las demás forman una biyección entre los dos conjuntos de $q$ puntos pesados restantes.
Cada valor pesado se mide en unidades de $T$.
La marca de valor $q+1$ da la mayor suma, aun si empata.
Ese máximo determina la pareja de la marca.
Si hay empate, quitar una copia del máximo deja el mismo multiconjunto.
Al comparar con los valores sin aumento queda un déficit único.
Incluso si el aumento produce una repetición, solo desaparece el valor de partida.
Por tanto se identifica también la pareja de la segunda marca.
Las dos rectas recuperadas son distintas y determinan el centro por intersección.

En una transición inicial entre livianos, las partes livianas están entre $q-3$ y $q-1$.
Solo se perdió un liviano y ningún pesado.
Como $q\ge5$, valen las ventanas disjuntas.
Una diferencia no nula de partes pesadas produciría diferencia total al menos $T-2>1$.
Luego coinciden todos los valores pesados emparejados, imposible para dos centros distintos.

**Transición desde un pesado.**
Mientras falte a lo sumo un liviano, los restantes superan el tamaño de una recta.
La pila no puede terminar en ese estado.
Por tanto se necesita una transición desde un pesado hacia un liviano.
Antes de la primera transición así falta como máximo un liviano.
Los rayos del nuevo centro conservan entre $q-3$ y $q-1$ livianos cada uno.
El centro previo necesita todas sus clases.
En particular debe ver al menos una clase sobre una recta íntegramente pesada.
Esto vale también si el centro previo es el cruce.
La clase tiene masa múltiplo de $T=q+1$.
Toda clase siguiente está a distancia al menos dos de esos múltiplos.
La contradicción no depende de cuáles pesados queden.

Comprobé la masa de los pesados dividiendo por $T$.
En la primera recta suman $2q+2$ y fuera de ella suman $q(q+1)/2$.
Para $q=5$ se obtienen 162 unidades pesadas y 20 livianas.
Expandir cada punto en su clase paralela produce la matroide requerida.
La prueba candidata es a mano y alcanza todos los planos proyectivos de orden $q\ge5$.

## 2. Control independiente

Escribí el [programa](revision_dos_rectas_pesadas/control.py) antes de leer el del autor.
El [registro](revision_dos_rectas_pesadas/control.log) usa Python 3.12 y NumPy con aserciones.
El control no interviene en la prueba.

Construí cada plano agregando las direcciones a un plano afín sobre un cuerpo primo.
Usé como rectas pesadas el infinito y la vertical por el origen.
Las marcas corresponden a pendientes uno y cero.
En la vertical numeré los puntos finitos por orden creciente de ordenada.

Para comprobar la condición necesaria emparejé las masas ordenadas de menor a mayor.
Si existe algún emparejamiento con diferencia absoluta máxima uno, éste también sirve.
En efecto, las primeras $i$ masas de un lado usan $i$ masas del otro.
Estas no superan la masa de posición $i$ del primero más uno.
La misma comparación inversa prueba la afirmación.

| Orden | Puntos | Masa | Parejas iniciales de livianos |
|---|---:|---:|---:|
| 5 | 31 | 182 | 380 |
| 7 | 57 | 394 | 1722 |
| 11 | 133 | 1190 |

Ninguna pareja inicial de livianos admite el emparejamiento.
Para orden cinco recorrí además todas las transiciones posibles desde un pesado.
Hay once elecciones de centro pesado y veinte de liviano siguiente.
Para cada pareja quedan veinte posibilidades de liviano omitido, incluida la ausencia de omisión.
Permití cualquier subconjunto de los otros diez pesados, incluso en estados inalcanzables.
En las 4505600 pruebas comprobé la masa mínima dos de las clases siguientes.
En 4352400 estaban presentes todas las clases anteriores.
En ninguna de ellas hubo emparejamiento con diferencia absoluta máxima uno.
En las restantes faltaban cortes.

## 3. Restricción con seis pesados para orden cinco

En cualquier orden $q\ge5$ se puede borrar el cruce del plano.
Conserve solamente las dos marcas sobre la primera recta.
Borre también $z_1$ de la segunda.
En unidades de cuatro, las marcas valen $q$ y uno.
Los puntos conservados de la segunda recta valen $j-1$.
Los puntos del plano borrados se interpretan como contribuciones nulas.

Los livianos conservan sus cantidades por clase.
Cada biyección original entre ambas rectas sigue definida usando las posiciones borradas.
El rayo hacia el cruce tiene valor pesado cero.
La mayor suma vale $q+j-1$ y las demás no superan $q$.
Se recuperan sucesivamente las dos parejas de marcas, como antes.
La primera transición entre livianos sigue descartada porque $4-2>1$.

El pesado anterior al siguiente liviano necesita todas sus clases.
Una es íntegramente pesada.
Las demás tienen $q-2$ o $q-1$ livianos, pues el pesado no es el cruce.
Sus partes livianas difieren en dos como máximo de las correspondientes del nuevo centro.
En esas posiciones coinciden por tanto las masas pesadas.
La masa pesada común a ambas listas es la de los pesados aún presentes.
Esto excluye al centro pesado anterior en ambas listas.
Se obtiene igualdad también en la posición de la clase íntegramente pesada.
Su diferencia de masa total es entonces al menos $q-3\ge2$, contradicción.

El control adicional usa los mismos planos y todas sus parejas iniciales de livianos.
Quedan descartadas en las tres restricciones.
También probé todos los subconjuntos restantes de pesados para órdenes cinco y siete.

| Orden | Puntos | Masa | Transiciones ensayadas | Con todas las clases anteriores |
|---|---:|---:|---:|---:|
| 5 | 26 | 84 | 76800 | 57600 |
| 7 | 50 | 158 | 1806336 | 1538208 |

No hubo emparejamientos posibles entre dos listas completas.

## 4. Segunda vuelta

Releí la versión con la restricción y el corolario del §7.
La perturbación coincide exactamente con [Rigidez de las pilas virtuales](SECCIONES_PURAS.md), §5.
Si hubiera un eje con todas sus secciones puras, habría una pila virtual con espesores.
Su descenso daría la pila real descartada.
Esta consecuencia usa los nuevos pesos, sin atribuirla a las masas 84 o 182.

Revisé también el control de prefijos del autor.
Las listas restantes determinan la diferencia acumulada porque la diferencia total vale uno.
La prueba por residuos es necesaria al borrar cualquier subconjunto de pesados.
Conservar posiciones incluso vacías relaja la prueba.
El caso reducido controla directamente las masas y descarta las listas incompletas.
Reproduje ambos registros finales sin diferencias.
No quedan observaciones pendientes.
