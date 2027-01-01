# Revisión de Elección de un lado de cada caja

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Elección de un lado](ELECCION_DE_UN_LADO.md), abreviado EL, con [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md) y [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md). Para el lema de EL, §2, una vez restringidos al soporte de rango tres basta contar el coeficiente de cada subconjunto antes de enviar las indeterminadas al anillo de grupo. El vacío tiene coeficiente $1-\#\{L\}+\sum_p(f_p-1)-T_S=0$. En un punto se recibe $1-f_p+f_p-1=0$, y en un conjunto de rango dos se recibe cero por la unicidad de su recta. Quedan con coeficiente uno los generadores. Las coincidencias entre clases de subconjuntos conservan esta igualdad formal, también con torsión.

Al extraer el opuesto del coeficiente neutro, una terna activa contribuye cero si su suma total se anula, pues entonces las tres sumas por parejas son no nulas. En otro caso contribuye entre uno y cuatro. Para el grupo binario la contribución vale cuatro. La desigualdad $T_S\ge |S|-2$ se inicia con $T_S=1$ para una base. Toda extensión por un punto agrega al menos dos incidencias en la suma de $|L|-1$ y una unidad en $|S|$. Por ello la cota detecta el rango desde cuatro puntos y la base se verifica por recepción directa.

El cociente de EL conserva la información de los vectores unitarios enteros. Si el soporte del cociente tiene tamaño $l$, los $m-l$ unitarios restantes siguen siendo combinaciones de las columnas sobre cualquier cuerpo. La igualdad del rango con $m-K$ exige $l=K$ por la colinealidad. En tal caso esos $m-K$ vectores ya generan la imagen sobre el cuerpo. Una columna con alguna entrada uno en la recta no podría estar en esa imagen. Este último paso usa que cada lado es un conjunto.

## 2. Alturas y segunda lectura

En cada eje el sitio de una caja suma la parte actual y las partes eliminadas en ese eje en el camino desde la raíz. Esas partes son disjuntas por el etiquetado de Orígenes y subconjuntos, §3. Para recuperar el lado resta sustraer el sitio del último ancestro correspondiente, o cero en ausencia de tal ancestro. Al restringir esta igualdad pueden quedar términos nulos, sin afectar la generación de los lados supervivientes. La unicidad de representación del total separa los pesos de subconjuntos por adición del complemento.

En la igualdad de alturas se puede pasar a otra elección entera de pesos en la misma cámara, fuera de los finitos hiperplanos de Descenso por fracciones. No se necesita imponer otra vez la unicidad de representación del total en el nuevo punto. La partición ya viaja con etiquetas por Orígenes y subconjuntos, §5. Las alturas distintas y el orden de las proyecciones se conservan. Los espesores del caso extremo de Descenso por fracciones determinan prefijos por las diferencias de alturas sucesivas. La masa inicial y cada suma posterior son indicadores de subconjuntos. La igualdad de un hueco con un grupo o con una duración compara la diferencia entre una masa de prefijo y dos coordenadas con una suma de pesos de puntos diferentes. El límite de cuatro de EL, §3, es suficiente para los coeficientes absolutos. Las igualdades son entonces de formas y vuelven a los pesos dados. En segunda lectura comprobé las hipótesis de ambos argumentos de transferencia y los casos del soporte pequeño en el cociente. Sin objeciones.

## 3. Control independiente

Escribí el [programa](revision_eleccion_de_un_lado/prueba.py) antes de leer el del autor. El [registro](revision_eleccion_de_un_lado/prueba.log) se reproduce desde su carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Se buscan repartos por cubrimiento exacto. En cada paso, un generador de máxima cardinalidad aún pendiente solo puede ser recibido por una terna cuya unión sea ese mismo conjunto, porque cada terna recibe su propia unión. Se prueban las divisiones en tres partes no vacías, sin condiciones de árbol. Verifiqué las 29 776 asignaciones en los tres grupos de EL, incluida la identidad completa en el anillo de grupo para los soportes de rango tres. En las 9 558 elecciones construí bases triangulares del subgrupo mediante identidades de Bézout, comprobé cada unitario y calculé independientemente los rangos módulo dos, tres y cinco.

| Puntos | Mayor recta | Elecciones de rango mínimo en mi reparto |
|---:|---:|---:|
| 5 | 2 | 148 |
| 6 | 3 | 22 |
| 6 | 5 | 1 |
| 7 | 3 | 130 |

Reproduje ambos registros. Las cantidades de elecciones de cada rango pueden cambiar con el reparto. Los mínimos y los tamaños del barrido coinciden.

## 4. Observación adicional del revisor sobre el grupo binario

Esta observación queda propuesta para una revisión separada. Sea $N$ simple de rango $q\ge1$ con $m$ puntos y sea $K$ el tamaño máximo de un hiperplano. Use un reparto de los generadores en familias con $q$ lados disjuntos no vacíos, con la misma definición de recepción que en EL y sin exigir árbol. Si $S$ tiene rango $q$, la cantidad de familias que cortan a $S$ en números impares en todos los lados es
$$
 b(N|S)=\sum_{\substack{X\subseteq S\\r(X)=q}}(-2)^{|X|-q}
      =T_{N|S}(1,-1)>0 ,
$$
donde $T$ es el polinomio de Tutte. En efecto, antes de dividir por $(-2)^q$ cada lado que corta a $S$ en $d$ puntos aporta la suma $(-1)^d-1$ por los subconjuntos no vacíos de ese lado.

Para la positividad de $b$ en una matroide simple se induce en la cantidad de puntos. Una base da uno, incluida la vacía. Si hay más puntos, tome un punto $x$ que no sea colazo. Al separar los generadores que lo contienen se obtiene $b(N)=b(N\setminus x)+b(N/x)$. La eliminación sigue siendo simple y conserva el rango. La contracción no tiene lazos porque $N$ es simple. En ella cada clase paralela de cardinal $d$ aporta $(-1)^d-1$ si se la usa, así que se suprimen las clases pares y se reduce cada impar a un punto. Si se pierde rango la contribución es cero. Si no se pierde, es el valor de $b$ en una matroide simple menor. La contribución estrictamente positiva de la eliminación prueba el resultado.

Elija un lado por familia. Si el espacio ortogonal de sus indicadores sobre $\mathbb F_2$ tiene dimensión $l$, existe una proyección sobre $l$ coordenadas que es un isomorfismo en ese espacio. La preimagen del vector de unos tiene soporte de tamaño al menos $l$. Este soporte no genera, pues en cada familia hay un corte de cardinal par con el lado elegido. Así $l\le K$. El rango mínimo es $m-K$ en característica dos, pues se puede elegir en cada familia un lado disjunto de un hiperplano máximo. El mismo mínimo se obtiene en característica cero usando un menor entero impar de orden $m-K$. Este argumento por sí solo no caracteriza todas las elecciones de rango mínimo.

El programa comprueba la suma de $b$ y la regla de contracción en 25 geometrías binarias de rangos dos a siete con 144 eliminaciones de puntos que no son colazos.
