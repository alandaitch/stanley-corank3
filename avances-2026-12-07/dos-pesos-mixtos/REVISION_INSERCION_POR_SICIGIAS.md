# Revisión de Inserción por sicigias y prueba por alturas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lecturas

Conforme en las dos vueltas con [Inserción por sicigias](INSERCION_POR_SICIGIAS.md), §§1–7.
El argumento de los cruces es puntual, incluso para necesidad a un peso individual.
El elemento lineal que suma las variables actúa inyectivamente en cada cociente de cilindro por la variable libre y por tanto en la unión.
El cálculo del último paso de Koszul y el cambio de base para aislar la forma regular dan la cota de grados utilizada.
La inclusión de las colas trasladadas se factoriza en cada sumando por una potencia positiva de una variable, que anula la homología de Koszul.
Así las dos sucesiones exactas y sus corrimientos son los indicados.
En los multigrados positivos el cambio de signo de los generadores exteriores convierte la diferencial en diferencias de valores sobre aristas.
El cociente por la función constante es compatible con el paso a los grafos de los monomios iniciales.
Verifiqué por separado los multigrados con un cero y con al menos dos.

También comprobé que el árbol de triángulos vacíos da la resolución del §5.
En cada multigrado, la propiedad de caminos da una incidencia aumentada de árbol cuando aparece algún generador.
Se incluye el caso de un contacto de borde.
En el §6 el primer contacto tiene el mismo grado total que el tercer generador, pero no su multigrado.
La cancelación numérica no elimina el control local de los tres aumentos.
El defecto de la segunda elección de sitios ocurre en el aumento del primer eje.
En el ejemplo de seis puntos, la transversal deja a $X^3$ sin ascenso transversal y de ahí el defecto de borde.

## 2. Otra prueba y lista de todos los defectos

Usamos las notaciones del texto.
Se puede sustituir el argumento de Koszul por la siguiente cuenta, que además identifica los maximales de cualquier grado incluso si falla la pureza.
Se conserva la hipótesis (1).

En grado $j\ge d+1$ hay exactamente $R(1)$ puntos de $C$.
Como son tantos como rayos y cada rayo contribuye a lo sumo uno, las transversales tienen grado a lo sumo $d+1$ y no hay cruces en esos grados.
Así para $|x|>d$ el grafo $D_C(x)$ es vacío o tiene un vértice unido a todos, correspondiente al único cilindro de $x$.

Suponga la condición de cruces (3) de la nota, necesaria y suficiente para la serie por su §2.
Cada punto de $C\setminus\Gamma$ tiene un único cilindro.
También todos sus múltiplos dentro de $C$ tienen ese mismo cilindro, por cierre bajo divisores de los demás.
En cada rayo del cilindro de eje $i$ sea $h$ la longitud de la fibra inicial de $\Gamma$, admitiendo cero.
Todo nuevo maximal tiene que ser el punto de coordenada $i$ igual a $h+f-1$ sobre algún rayo.
En efecto, los demás puntos agregados admiten aumento en el mismo rayo y cada punto inicial tiene un aumento permitido en algún cilindro.

**Lista exacta.**

- Por cada $x\in\Gamma$ y cada componente de $D_C(x)$ sin ningún $j$ con $x+e_j\in\Gamma$, tome $x+fe_i$.
  Aquí $i$ es el índice del único cilindro que contiene a los sucesores de esa componente.
- Por cada $y\in C\setminus\Gamma$ con $y_i=0$ y sin ningún sucesor transversal $y+e_j\in C$, $j\ne i$, tome $y+(f-1)e_i$.

Estos y solo estos son los maximales de $\Gamma_f$, sin repeticiones.

**Demostración.**
Si $h>0$ escriba $x$ para el último punto inicial del rayo.
El candidato $x+fe_i$ queda en $U_i$ fuera de $\Gamma$.
Su aumento en la dirección $j\ne i$ solo es posible en $U_i$.
Allí la fibra transversal siguiente, si existe, tiene longitud inicial a lo sumo $h$.
El aumento cabe si y solo si la longitud es exactamente $h$.
Esto equivale a $x+e_j\in\Gamma$ y $x+e_i+e_j\in C$.
En efecto el último punto, cuando está en $C$, está en $U_i$ por ser múltiplo de $x+e_i$.

En la componente de $i$, todos los sucesores ausentes de $\Gamma$ que se alcancen sin pasar por un sucesor presente tienen el mismo cilindro $U_i$.
Esto se sigue paso a paso porque una arista implica un múltiplo común en $C$.
Si se llegase a un primer sucesor presente $x+e_j$, el mismo argumento lo pondría en $U_i$, por lo cual se uniría directamente con $i$.
Así no hay aumento del candidato precisamente si la componente no tiene sucesor presente.
En sentido inverso, en cualquier componente sin sucesores presentes, el único cilindro de uno de sus sucesores obliga por la misma razón al mismo cilindro en todos.
Su índice $i$ pertenece a esa componente porque desde el sucesor se puede aumentar en $i$.
Queda descrito el caso $h>0$.

Si $h=0$ llame $y$ al inicio del rayo.
La fibra ya está fuera de $\Gamma$ desde $y$ y pertenece solo a $U_i$.
Una extensión transversal es posible exactamente cuando $y$ admite ese aumento en $C$.
Se obtiene la segunda parte de la lista.
No se repiten puntos por la unicidad del cilindro y porque dentro de él cada rayo tiene un solo extremo.

Finalmente, para $x\in\Gamma$ de grado menor que $d$ hay un sucesor presente por pureza inicial.
Por tanto en ese grado la primera parte solo da defectos cuando el grafo tiene al menos dos componentes.
En grado $d$ cuenta todas las componentes.
En la segunda parte el extremo es bajo exactamente cuando $|y|\le d$, por la cota transversal.
Esto recupera ambas condiciones del teorema. $\square$

## 3. Pruebas independientes

Escribí y ejecuté [el control de cilindros](revision_insercion_por_sicigias/control.py) y [el de contactos](revision_insercion_por_sicigias/contactos.py) antes de consultar el programa del autor.
Reproduje [el primer registro](revision_insercion_por_sicigias/control.log), [el segundo](revision_insercion_por_sicigias/contactos.log) y el registro del autor sin diferencias.

El primer control toma ideales transversales de grado a lo sumo $b$, según los valores de $c,d,b$ del registro.
Se conservaron únicamente las listas de índices no decrecientes en la enumeración de las transversales, sin suponer que otras elecciones sean isomorfas.
En cada caso admitido por (1) se prueban todos los ideales iniciales puros compatibles, los grafos locales, los cruces, la serie y la pureza para $f=1,2,d+4$.
De 11.668 elecciones, 5.576 verifican la condición de cruces y 3.392 también la pureza con la serie pedida.
Siempre que rige la condición de cruces, la lista completa de maximales se contrasta con el §2 de esta revisión.

El segundo control comprueba las 9.243 familias de triángulos vacíos sin repeticiones en masas tres a cinco, recorriendo todos los conjuntos no vacíos de sitios interiores.
Forma los cilindros directamente desde los generadores y comprueba la serie y los maximales para el peso uno.
También verifica la familia del §6 en 125 ternas de parámetros con tres pesos cada una y los defectos interior y de borde en doce pesos cada uno.
