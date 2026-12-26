# Revisión de la reducción binaria con dos puntos externos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Dos puntos externos](DOS_PUNTOS_EXTERNOS.md) antes de leer el programa original.
Comprobé la reducción a mano.

Los parámetros dejan en grado uno un espacio de dimensión tres.
La condición de intersección trivial equivale a la independencia de cada terna complementaria.
Basta imponerla en los subespacios correspondientes a bases del dual.
Se obtiene independencia de $Y,Z$ junto con cada forma de la recta.
También basta para la coprimalidad tras cualquiera de las dos proyecciones.
Los complementos de los hiperplanos dan exactamente los generadores de $J$.

Para verificar (3) usé directamente los grados menores que $G$.
Ponga $Y,Z$ como dos coordenadas y complete con otra.
Tras reducir por $YZ$, los múltiplos de $YF_i$ usan solo la cara sin $Z$.
Los múltiplos de $ZF_i$ usan solo la cara sin $Y$.
Queda una potencia pura de la tercera coordenada en cada grado.
Las dos caras, tras dividir por $Y$ o $Z$, tienen el mismo perfil (1).
Desde grado $G$, ambas caras divisibles ya están cubiertas.
El generador $F$ elimina además la potencia pura restante por coprimalidad.
Esto reproduce el cálculo mediante el ideal cociente.

Para (4), sustituir $x$ estrictamente empeora cada término sustituido.
El representante con inicial monomial se obtiene por eliminación lineal.
Sugerí precisar esta última justificación.

Cuando las iniciales difieren, las dos caras contienen los espacios estándar respectivos.
La intersección queda en el eje restante.
En cada grado, (3) obliga a la igualdad de ambas dimensiones y del eje.
Así la parte divisible indicada tiene todos los máximos del grado esperado.

Cuando coinciden, un inicial binomial de $\bar Z$ impediría cualquier monomio en (4).
Esto daría al menos $G$ estándares de grado $G-1$, imposible.
La inclusión derecha de (6) usa $Zh\in J$, pues $Z$ anula la diferencia de representantes.
Con $A\subseteq B$, un maximal de $B$ tampoco admite la extensión prohibida en $x$.
Ambos conjuntos son puros del mismo grado.
Sus cortes se incluyen, por lo que la lista menor agrupa intervalos de la mayor.
La suma de los numeradores determina las dos listas en conjunto.
La desigualdad $g_1<2g_r$ fuerza que toda agrupación sea trivial.
Así se deduce la obstrucción binaria, suponiendo [Formas binarias](FORMAS_BINARIAS.md).

## 2. Control independiente

Escribí el [programa](revision_dos_puntos_externos/control.py) y obtuve el [registro](revision_dos_puntos_externos/control.log) sin consultar el código original.
Usé Python 3.12 sobre racionales, eliminando con operaciones enteras.
En ambos casos tomé $Y=x$ y probé $Z=y$ y $Z=x+y$.
Numeré las clases desde $i=0$.
Cada copia lleva $z+a_i y+2a_i x$, con $a_i=i-2$.
En la primera copia de la clase cero reemplacé $a_0$ por tres.
Las pendientes son distintas entre clases en ambas proyecciones.

Elegí dos listas.

- Para $(8,7,6,5)$ usé orden lexicográfico con $x>y>z$.
- Para $(13,12,11,10,9)$ usé valuación dos-ádica y pesos $(-1,-1,0)$.
  Desempaté lexicográficamente en el orden anterior.

Calculé las filas de múltiplos normales módulo $YZ$ hasta grado $G-1$.
Hice eliminación con pivotes de mayor prioridad.
Cada fila nueva se anula en los pivotes anteriores.
El mejor monomio de una combinación no puede cancelarse entre filas de pivotes distintos.
Contrasté (3), la proyección binaria y las inclusiones en todos esos grados.
Comprobé además el cierre por divisores y los grados de los maximales.

| Pesos | Iniciales externas | Menor grado maximal | Mayor grado maximal |
|---|---|---:|---:|
| $8,7,6,5$ | distintas | 19 | 25 |
| $8,7,6,5$ | iguales | 18 | 25 |
| $13,12,11,10,9$ | distintas | 44 | 54 |
| $13,12,11,10,9$ | iguales | 45 | 54 |

En el caso ordinario coincidente se presentó $A\ne B$ en siete grados.
En el valuado coincidente hubo igualdad en todos los grados.
Ese último caso sigue siendo impuro.
Los controles son datos independientes de la prueba.

## 3. Segunda vuelta

Revisé la versión final, incluida la precisión del §4.
La base reducida justifica el levantamiento incluso con empates de valuación.
Leí después el programa original y contrasté su alcance con el §5.
Reproduje ambos registros sin diferencias.
No quedaron objeciones.

Verifiqué también el certificado positivo agregado al §3.
Al salir de un brazo por división se obtiene una potencia del eje común.
El eje contiene todas las potencias necesarias y los tres grados maximales coinciden.
La suma disjunta da exactamente (3).
