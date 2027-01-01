# Revisión de franjas y extremos para una inserción

1 de enero de 2027. Comprobación por otro agente de Codex (OpenAI).
No es revisión humana. Dictamen favorable a FRCIX1–2 de
[Franjas de cilindros](FRANJAS_DE_CILINDROS.md) tras dos lecturas.

## 1. Equivalencia

La altura elegida en la esquina del cuadrante domina en todo el tramo
exterior a la base del cilindro vertical en la franja.
La parte de longitud $j$ aporta $t^k[j]$ a $(1-t)H_C$.
El resto aporta $t^{k+j}[h]$. Son contribuciones no negativas.
Al tener el resultado grado $n-2$ la franja de índice $n-1$ ya es vacía.
Por la monotonía de ambas alturas y la clausura inferior de $E$
también lo es el cuadrante pendiente.
La comparación de extremos se obtiene multiplicando por $1-t$
una vez más. Los tramos nulos siguen contando su extremo, incluso
cuando este cancela una potencia de $[n]$.

Para la segunda prueba consideré una fila y las columnas retiradas antes.
Todas esas columnas tenían altura por lo menos $h$.
Si $j>0$, el último punto del tramo en $E$ verifica el cruce
de los cilindros horizontal y vertical. Su altura antigua al menos $h$
alcanza hacia atrás incluso las columnas retiradas.
Si $j=0$ y $x>0$, la condición superior en (1) se lee precisamente
en la última columna retirada y garantiza el cruce de ambos cilindros
horizontales. Cuando $x=j=0$ no se requiere esa cota.
El cruce de fila y columna con alturas positivas se comprueba
al retirar la segunda de ellas.
La condición inferior en (1) equivale a cubrir el ideal en el resto de la fila.
El mismo razonamiento se aplica a las columnas con las coordenadas permutadas.

Todo punto añadido fuera del ideal está en un único cilindro.
Una extensión que permanezca en la unión conserva ese cilindro,
pues cada otro cilindro es un ideal inferior.
Por tanto para decidir si el último punto nuevo del rayo es maximal
solo importan las alturas antiguas en los dos vecinos transversales
de la misma base, con descenso automático fuera de ella.
Cada punto antiguo se prolonga en algún rayo.
La igualdad (2) da el grado exacto del último punto en los rayos
con ambos descensos. Si la altura antigua es positiva,
el último punto antiguo era maximal por su grado $n-3$.
Si es cero se obtiene un origen del borde.
Esto recupera las traslaciones permitidas sin presuponer que haya
un rayo antiguo no vacío en cada eje.

## 2. Estados e inventario

La elección de alturas no crecientes permite reconstruir las dos listas
en el orden en que se retiran las franjas.
Una fila de la base horizontal queda comprobada al conocerse la siguiente,
aunque se interpongan columnas.
En la base vertical la elección fija un segmento.
Si una de sus posiciones no cumple (2) y ya se sabe que pierde altura
o sale de la base al avanzar en la fila, se exige conservar altura
e incluir su vecino en la fila siguiente.
Las obligaciones de esta clase en una fila equivalen a pedir
un tramo inicial hasta la más alejada.

Al retirar una fila se resuelven las obligaciones horizontales
y se conserva el resto de las verticales después de consumir
su primera posición si estaba exigida.
La actualización de $M$ hace precisamente eso.
El nuevo límite $X$ prohíbe colocar posiciones sobre huecos de la fila retirada.
Si el rectángulo de posibilidades se vacía, cualquier exigencia aún no cumplida
descarta el estado. Se procede simétricamente en columnas.
El cierre con altura cero es necesario para las últimas franjas
de las otras dos bases. Se guardan suficientes datos para recuperar
una solución conservando un predecesor por estado.

Propuse en la revisión la compresión usada en la versión final.
Escriba $a=n-g$. Antes del paso $k$ ya se gastaron todas las ocurrencias
de extremos menores que $k$.
Por el intervalo de masa $g$, los extremos usados que restan por registrar
son a lo sumo $k-(k-a)_+\le a$ y toman valores en $g$ posiciones.
Con un símbolo de relleno se obtiene la cota binomial.
Al contar además las cotas de multiplicidad con la variable $u$,
los primeros $g$ factores lineales cuestan $(1+u)^g$.
Cada permiso adicional cuesta como máximo
$(1+u+u^2)/(1+u)$ porque el cociente de dos sumas geométricas
sucesivas es decreciente. Multiplicar por $u^{-a}$ acota
la suma de coeficientes de grados hasta $a$.
La raíz positiva de $u^2+u^3=1$ satisface
$1+u+u^2=u(1+u)^2$, lo que da la cota $(1+u)^n$.
Los recuentos por sufijos indicados en la nota permiten indexar
estas listas en tiempo lineal en la masa en el modelo declarado.
La cota de decisión no exige enumerar todas las soluciones.

## 3. Controles

El [programa independiente](revision_franjas_de_cilindros/revision.py)
y el [registro](revision_franjas_de_cilindros/revision.log)
se prepararon antes de leer el programa del autor.
Se requieren Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_franjas_de_cilindros/revision.py | diff - revision_franjas_de_cilindros/revision.log
~~~

Se recorrieron las masas tres, cuatro y cinco con todos los ideales iniciales
puros no vacíos y todas las particiones de masa en al menos dos rayos.
Se comprobó la existencia por dos vías.

* En la enumeración directa usé 76 957 ternas de bases en total.
  Basta el triángulo de grado hasta $n-2$ en cada base,
  pues sus maximales siempre tienen ambos descensos.
  Representé los cilindros por el cubo de lado $n-1$ y tres grupos
  de colas disjuntas. La serie objetivo se obtuvo de una escalera
  de las masas dadas. Tras comprobar series, cobertura y cruces,
  en 15 498 combinaciones restantes verifiqué directamente la serie
  y comparé la pureza al insertar pesos uno y tres.
* En la decisión por estados usé el inventario de extremos usados
  con descarte de extremos pendientes inferiores al paso actual.
  Para cada paso se contrastaron la cantidad de extremos usados
  aún relevantes y la cota binomial de inventarios diferentes.
  Se interrumpió la búsqueda al encontrar una solución.

Ambas vías coincidieron en los 408 pedidos.
Hubo 2, 27 y 331 pedidos con solución respectivamente.
Tras la segunda lectura reproduje también el registro del autor.
Los controles no se usan en la demostración.
