# Revisión de cuatro unitarios con una terna colineal

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Alcance y resultado

Revisé [Cuatro unitarios con una terna](CUATRO_UNITARIOS_TERNA.md) en dos lecturas. Usé [Cuatro unitarios insertos](CUATRO_UNITARIOS_INSERTOS.md), abreviado CI, y su [revisión](REVISION_CUATRO_UNITARIOS_INSERTOS.md). No encontré brechas en el enunciado para $n\ge32$ ni en su consecuencia conjunta con CI. En la segunda lectura confirmé la precisión sobre el empate de las dos capacidades mayores.

## 2. Serie y colocación de las partes

Las cuatro rectas distinguidas se cortan dos a dos en un unitario. Sus conjuntos de dobles son disjuntos. La recta de tamaño $b$ aporta tres apariciones a la cuenta con multiplicidad de cada doble suyo y las otras distinguidas, dos. Esto explica $4n-3b-2X$ en (1). Sustituyendo la cota superior de $P$ de esa identidad se obtiene (2).

La nueva contracción tiene un único bloque de masa $2b+2$ sobre la recta común. La suma de las subdivisiones de la última parte compensa $2(d-f)$. Los cortes aumentan en uno y la masa total también. Se mantiene así la dominación de las esquinas. La redistribución deja fijo el tamaño $b$. Las otras tres rectas por más de un unitario tienen el mismo coeficiente por tamaño en los dos papeles posibles de CI. Las privadas también conservan sus contribuciones.

Si $s\ge10$, el segundo tamaño privado largo está acotado por $(2s+7)/4\le s-3$. Para cualquier parte de tamaño $k$ tras la primera se tendría en caso de fallo
$$
 H+\delta \ge f_1+f_2+f_3-3(k-1)+k+2(k-3)
             \ge n+2s-9>2s+1.
$$
En el caso especial de $s<10,b=0,f\le1$ la primera fila recibe sin dificultad todas las partes largas. Las divisiones de doses iniciadas en la cuarta fila conservan las subdivisiones requeridas.

## 3. Escasez de unos y núcleo

De las desigualdades del §3 para pocos unos se deduce $b+X\le12+g-2H/3$, luego $H+b+X\le21$ y $T+b+X\le19$. La cuarta fila recibe al menos seis doses. En el reparto por paridad elegimos $d,f$ con la misma paridad. Si $T<o$ y la cuarta capacidad es impar, se requiere un uno en esa fila. De ser $T=0$, la cota $3q\le1+2\#\{t\text{ impar}\}$ da $q=2$ y tres tamaños impares. Si dos de ellos son malos, lo son los tres y las capacidades primera, tercera y cuarta son impares. Esto contradice $T+q\ge o$. Así se puede reservar el uno. Proviene del uno de la tercera fila o de subdividir su parte impar larga. Las impares restantes van de dos en dos a las primeras filas, cuya capacidad individual supera $H$.

Al retirar el cuarto unitario la diferencia de costes de la recta común es $(2b-1)_+-2(b-1)_+=[b>0]$. En la rama de pocos unos basta por tanto el caso de CI con presupuesto a lo sumo $2n-3$. En las ramas restantes con presupuesto $2n$ y hasta dos caras activas, importan las posiciones de los bloques compartidos. Si $b=0,f\le1$, la primera fila es al menos tan grande como la segunda y se elige la primera en caso de empate. Así, cuando solo hay una privada larga y los compartidos son pequeños, se puede mover esa privada al vértice 2. Si hay otra se coloca en el vértice 3. El bloque $d=2$ posible en el vértice 1 no prescribe cono ni cambia esas posiciones. Se mantienen los dos extremos de la cara 3.

## 4. Comprobaciones

Escribí el [programa](revision_cuatro_unitarios_terna/prueba.py) antes de leer el del autor. El [registro](revision_cuatro_unitarios_terna/prueba.log) incluye pruebas de capacidades y de asignaciones de paridades. En $369$ geometrías pequeñas se construyeron las rectas, se contaron los complementos de rango tres por cardinalidad y se calculó la transformación a $h$. Por separado se generaron los maximales tras permutar los tamaños de parejas y se contaron sus divisores por columnas. Coincidieron los $7072$ coeficientes.

En la segunda vuelta se reprodujeron los dos registros con Python 3.12.16 y aserciones activas. Los controles no intervienen en la prueba a mano.
