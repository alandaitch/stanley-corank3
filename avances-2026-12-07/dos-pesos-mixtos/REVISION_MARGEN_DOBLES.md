# Revisión independiente del margen de los dobles

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [Margen de los dobles](MARGEN_DOBLES.md) antes de leer el programa del autor.
No hallé errores de prueba.
Pedí precisar $b\ge2$ al comenzar el §5.
Para $b=0$ se tiene $J=P-1$, según el §4.

### Dependencias a mano

Verifiqué los pasos usados de [Diferencias](DIFERENCIAS.md).
La fórmula del numerador y el recorte de pesos dan el orden de signos.
El tablero realiza los tramos sin caídas.
Para pesos de al menos tres se usan dominós y paridad.
La eliminación de dominós conserva un tablero inferior.
Al final, las diagonales completas permiten saturar el color minoritario.
El emparejamiento de representantes impares del §4.2 usa rectas puras distintas.
Esto basta para el criterio de dominós.

De [Caída final](CAIDA_FINAL.md) se necesitan las cuentas y la cobertura tricolor.
Las cuentas del §2 salen del numerador sin restricciones sobre $s$.
En el §3 cada servidor ausente aumenta una sola de las tres coberturas.
En total faltan tantos servidores como filas más columnas.
La primera sombra cubre el tablero.
Las demás recuperan los grados anteriores.
Las dos reducciones asistidas del §1 quedan fuera de la demostración.

Revisé también los casos de borde del §2 de Margen.

- Para tres exteriores independientes, las losas cuentan soportes por inclusión y exclusión.
  Cada soporte generador toca algún exterior.
  Esto justifica usar [Marco sin interior](../../continuacion-ponderada/local/MARCO_SIN_INTERIOR.md).
- Para exteriores colineales, el primer exterior da una suma directa.
  Al agregar el siguiente exterior, el primer grupo absorbe al anterior.
  Si las rectas comparten un punto, inclúyalo en el primer grupo desde el inicio.
  Los demás cortes se trasladan exactamente por el peso agregado antes.
  Así basta la identidad de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md).
- En los núcleos pequeños, el ideal simple se obtiene directamente.
  Con cuatro dobles y una terna, el dual simple tiene tres bases unitarias.
  Su vector es $(1,2)$.
  En los otros núcleos vale el ideal uniforme.
  Para [Cubo](../../continuacion-ponderada/raiz/CUBO.md), cada grupo pesa una o dos unidades antes de dilatar.
  Toda ventana de dos enteros interiores admite un corte.
  Así cabe la proyección del ideal simple.
  La dilatación conserva esa inclusión.
  Para [Colineales](../../continuacion-ponderada/geometry/COLINEALES.md), también sirve esa inclusión inicial.
  Después basta ordenar los centros por cantidad decreciente de parejas exteriores.
  Los cortes anteriores siguen presentes en las particiones refinadas.

Ninguno de estos pasos necesita cálculos finitos por máquina.

### Cuentas del margen

Puse $T=H+e+m$.
La expresión $L=2(3h_r-T)$ es par.
Entonces $L>-6$ equivale a $h_r\ge\lfloor T/3\rfloor$.
La cota (3) usa $2H\ge em$.
Para (4), quite la parte máxima.
El resto suma hasta $e$ y cada parte mide hasta $e-1$.
La convexidad da la cota de $D$.
En el borde $m=8,e=5$, la igualdad exigiría partes positivas todas iguales a tres.

La cuenta de $J$ resta $j_A-1$ por cada recta con dobles.
Para probar $P>0$, los pares cruzados necesitan incrementos en rectas distintas de la máxima.
Con unitarios no colineales se requieren al menos $2u-3$ incrementos.
Con unitarios colineales, se requieren al menos $u-1$.
Revisé las excepciones de tres unitarios y cuatro dobles.
La restricción sobre puntos exteriores elimina las excepciones indicadas.

En el §6.1, para $m=9,X=3$ falta excluir $D=6$.
La igualdad en (6) concentra los tres incrementos en una parte.
Resultaría $X=4$.
En el §6.2 confirmé los máximos $11,9,7$ de $D$.
Con cinco dobles, cada terna reemplaza tres pares y mantiene $E$.

En el §6.3 aumentar una parte máxima cambia $D-2X$ en $X-2>0$.
Así se permite completar el presupuesto.
Las partes iniciales secundarias miden hasta uno.
Esto justifica el coeficiente de $q-v_1$.
En el §6.4 vale
$$
 \sum_A\lceil\lambda_A/2\rceil
 =\sum_A\lambda_A-\sum_A\lfloor\lambda_A/2\rfloor\le m-D/X.
$$
Usar la cota superior de $D$ es correcto porque $3/X-1\le0$.
La última sustitución usa $e\ge8$ y da $4e-33\ge-1$.

## Control independiente

Escribí [otro programa](revision_margen_dobles/contrastar.py) antes de ver el del autor.
Use Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_margen_dobles/contrastar.py
~~~

Enumeré espacios etiquetados dejando al menos cuatro puntos fuera de cada recta.
Elegí las rectas largas sin repetir pares.
Completé los pares restantes.
Con seis puntos sale un espacio.
Con siete puntos salen 5596.
Para cada $b$, asigné peso dos a los primeros $b$ puntos.
Las etiquetas permiten trasladar cualquier asignación a esa forma.

Conté conjuntos generadores directamente por tamaño.
Para $k\ge3$ hay
$$
 G_k=\binom nk-\sum_L\binom{w_L}k.
$$
En efecto, un conjunto de ese tamaño ocupa al menos dos clases.
Si no genera, pertenece a una sola recta.
Calculé
$$
 h_{m-d}=\sum_{k\ge3+d}(-1)^{k-3-d}\binom{k-3}dG_k
 \quad(d=0,1,2).
$$

El [registro](revision_margen_dobles/registro.txt) contiene 44775 casos ponderados.
De ellos, 17523 presentan la única caída final.
Aparté 1133 por las condiciones del núcleo.
Los 16390 restantes admiten la cota de cobertura.
También comprobé 52691 particiones del §3 con $4\le m\le26$.
Para el §6.3 probé 11367 distribuciones con incrementos concentrados, $4\le k\le12$ y $0\le q\le13$.
Estos datos no intervienen en la demostración.

## Segunda vuelta

Verifiqué la precisión del §5 y el control agregado al §7.
Revisé el programa del autor después de terminar el mío.
Reproduje ambos registros sin diferencias.
El conteo del autor toma representantes por órbita y luego todas las asignaciones.
Esto explica los distintos tamaños de ambos controles.
No quedan observaciones pendientes.
