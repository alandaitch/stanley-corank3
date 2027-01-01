# Revisión independiente de la segunda terna

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

Revisé el §5 de [Un ciclo de cuatro enlaces](CONO_DE_TRES_ANCHOS.md).
Tomé como premisas la inserción del §2 y las fórmulas locales de FPUX.
Usé también AETE1 para la conclusión sobre el matroide.
El control independiente se escribió sin consultar otros programas ni registros.

## Primera vuelta

Con $p=c+1$ y $x=c+2$, la pareja $p,x$ da el coste $f(r)$.
El orden contrario da $-f(r)$.
Entre columnas del mismo ancho el coste es cero.
Los dos órdenes de la pareja terminal están disponibles dentro de la terna.
Por tanto las idas y regresos terminales dan la imparidad de $f$.

En el primer circuito corto las tres operaciones iniciales de pareja izquierda o derecha
llevan las fases de cero a $(2,-1,-1)$.
Las últimas tres recuperan las fases nulas.
Solo cuentan los montos $-1,-1,2$ dirigidos de $x$ a $p$.
El segundo circuito usa seis permutaciones de fases y recupera $(2,1,0)$.
Desde $x$ hacia $p$ salen $1,1,-2$.
En el otro sentido salen $2,-1,-1$.
Las cotas de contacto de la nota valen también para $c=3$.
Los dos signos obligan a $f(2)=2f(1)$.

En el cuadrado se debe cuidar la paridad de los ajustes.
La segunda fase en el origen de un enlace es $b+2j-2i$.
En su destino vale $a$.
Cambiar $i$ o $j$ en un vértice conserva la clase requerida módulo $\gcd(c,2)$.
Cada ajuste se logra repitiendo IFC seguida de IAL en la pareja derecha.
El paso de monto cero conserva las fases exigidas incluso si se usa IFC.
En ambos sentidos los montos no nulos satisfacen el contacto del §2.
Así se obtiene la recurrencia con paso dos.

## Segunda vuelta

Volví a comprobar los extremos de la recurrencia.
Para $c=2$ basta la imparidad.
Para $c=3$ la igualdad inicial da $2f(1)=-f(1)$.
En módulo impar los pares llegan a $c-1$ y determinan los impares por reflexión.
En módulo par los pares llegan a $c$, que representa cero.
Después los impares tienen los dos extremos nulos.
La progresión impar puede tener solamente dos entradas.

Tras restar el área, las tres sustituciones del §4 se aplican sin cambiar sus cocientes.
Implican $\alpha=0$ y $\beta\le0$.
Para el otro signo verifiqué la pieza de ancho $c+3$ y altura $2c-1$.
En el primer rectángulo la edad máxima es $(c+2)+c-2=2c$.
De la segunda marca se pierde exactamente la primera marca a distancia $c$.
Las predecesoras de la primera a distancia $c$ quedan en su rectángulo salvo una.
La marca siguiente sube $c$ filas y retrocede una abscisa.
Su suma de coordenadas aumenta en $c-1$.
Las celdas del borde contiguo izquierdo tienen una marca ordinaria a menos de $c$ pasos.
Esto justifica la suma de las frecuencias por columna.
El promedio $3-1/c+1/(2c-1)$ es estrictamente inferior a tres para todo $c\ge2$.
Así $\beta=0$.

No encontré objeciones pendientes a la prueba candidata de CRTX2.

## Comprobación reproducible

El [programa independiente](revision_de_la_segunda_terna/ciclos.py) usa Python 3.12.
Se reproduce el [registro](revision_de_la_segunda_terna/ciclos.log) con un proceso.

~~~sh
cd revision_de_la_segunda_terna
python3 -B ciclos.py | diff - ciclos.log
~~~

* Para $3\le c\le101$ verifiqué 198 circuitos cortos.
* Para $4\le c\le101$ verifiqué ambas orientaciones del cuadrado por cada $2\le r\le c-2$.
  Usé una traslación por diferencia, con $9\,702$ recorridos y $1\,028\,020$ pasos no triviales.
* Construí físicamente los circuitos cortos hasta $c=15$ y los cuadrados hasta $c=12$.
  Medí respectivamente 553 452 y 4 812 036 celdas en cilindros periódicos.
  El barrido utiliza la recurrencia de distancias hacia arriba y a la derecha.
  Se compararon todos los coeficientes con el error esperado antes de usar la imparidad.
* Para $2\le c\le101$ comprobé la última pieza de densidad.
  Hasta $c=25$ agregué las dos primeras columnas y sus contactos durante un período común.
  Estas pruebas de densidad midieron 1 393 342 celdas.

No hubo discrepancias. Las verificaciones finitas complementan el argumento a mano.
