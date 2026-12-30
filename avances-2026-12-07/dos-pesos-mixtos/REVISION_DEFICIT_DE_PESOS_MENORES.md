# Revisión de Déficit de pesos menores

30 de diciembre de 2026. Revisión independiente por otro agente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Déficit de pesos menores](DEFICIT_DE_PESOS_MENORES.md).
No encontré objeciones matemáticas a DPM1.
Usé DMB1 y DMB3 con las hipótesis de [Dos marcas](DOS_MARCAS_POR_BLOQUE.md).

**Piezas.**
El numerador de cada transversal da (2) al extraer coeficientes.
Cada término negativo usa una pareja de menores.
Hay $O(1)$ parejas así.
La cantidad de incidencias de cada menor crece al menos proporcionalmente a $E$.
Se usa la masa acotada de cada transversal.

La cuadrícula de cuatro marcas tiene los mismos cortes horizontales en ambas filas.
También coinciden los cortes verticales en ambas columnas.
Cada celda alcanza primero la esquina asignada.
Se obtiene (3), también para $i=j$.
Todos los triángulos quedan en el rectángulo aunque se superpongan.
Los cuatro rectángulos del marco son disjuntos y cumplen las dimensiones de DMB1.
Solo el interior puede aportar déficit.

La recursión sustituye cada resta por términos positivos de índices presentes.
La profundidad es menor que $a$ porque cada sumando inicial es positivo.
El coste total para las restas queda acotado independientemente del tablero.
Se descuenta de las incidencias crecientes.
Los términos adicionales de (1) se pagan directamente con DMB2.

**Contorno.**
Un rayo excepcional contiene un menor o un punto de peso superior a $h$.
La cuenta de parejas entre rayos del segundo tipo sigue siendo $O(G)$.
La masa ajustada introduce a lo sumo una nueva excepción.
Tras retirar los rayos cortos, la masa exterior mínima cambia en $O(1)$.
Así sigue habiendo $o(E)$ excepciones.
Si la masa prescrita pierde el máximo, su diferencia con el nuevo máximo está acotada.
Reservar esa pareja pierde $O(1)$ en la cota de suma de masas derechas.
La capacidad alcanza incluso tras descontar la reserva constante para los rayos cortos.

Al descontar $H-C$ de las alturas iniciales se obtiene la escalera indicada.
La partición de los extremos en intervalos de longitud $a$ protege todas las marcas.
En particular los triángulos quedan dentro de la escalera por cierre inferior.
Cada rectángulo tiene distancias exactas dentro de esa escalera.
Al unir otras piezas, las cuentas de índices menores que $a$ se conservan.
Los demás pasos de absorción usan las cotas de DMB con altura inicial reducida.
El coste de los pasos intermedios es $O(G)$ por la cota cuadrática de excepciones.

Los déficits negativos tras descontar la escalera usan sumas de pesos presentes.
El número de piezas especiales sigue siendo $O(G)$.
El área del tablero dividida por $G$ tiende a infinito.
Reservar esas piezas deja una cuadrícula común con las pérdidas anunciadas.

## 2. Control independiente

Escribí y ejecuté el [programa](revision_deficit_de_pesos_menores/prueba.py) antes de consultar el control del autor.
El [registro](revision_deficit_de_pesos_menores/prueba.log) contiene las comprobaciones siguientes.

- Para $2\le a\le14$ comprobé 364 piezas de cuatro marcas.
  Verifiqué la recursión para las 16 369 composiciones de sumas positivas menores que $a$.
- Para $2\le a\le8$ comprobé 1904 escaleras cortas.
  Tomé de uno a tres rayos cortos y $C=a,3a$.
  Verifiqué las alturas, la cobertura, los márgenes de marcas y los déficits.
- Con semilla fija comprobé 2000 recortes con posibles inserciones ordinarias.

Ejecutá desde esta carpeta con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_deficit_de_pesos_menores/prueba.py
~~~

## 3. Segunda vuelta

Sin cambios de fondo entre las vueltas.
Revisé el orden de las inserciones y los signos de las restas del borde.
Reproduje el [registro del autor](deficit_de_pesos_menores.log) después de completar mi control.
No encontré objeciones pendientes.
