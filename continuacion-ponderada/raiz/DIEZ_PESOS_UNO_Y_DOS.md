# Diez puntos con multiplicidades uno y dos

**Teorema.** En corrango tres, diez clases paralelas del dual admiten pesos uno o dos arbitrariamente.
El vector resultante es una O-sucesión pura.
También se pueden multiplicar todos los pesos por un entero positivo común.

**Reducciones.** Sea $d$ la cantidad de dobles y sea $W=10+d$.
Con hasta tres dobles se aplica la [prueba general](TRES_DOBLES_MASAS_INTERMEDIAS.md).
Diez dobles se obtienen por [dilatación](CUBO.md) del caso simple.
Una recta de longitud al menos cinco queda cubierta por los [casos colineales](../local/CINCO_ANCLAS_EFECTIVAS.md).
También quedan cubiertas las [masas máximas hasta seis](../local/MASA_SEIS_COMPLETA.md).
Quedan longitudes hasta cuatro y una recta principal de masa $K\ge7$.
Contiene tres dobles y un unitario, o cuatro dobles.

**Inventario.** Escribimos $(A,B)$ para las cantidades principales de dobles y unitarios.
Inicialmente hay $\binom d2$, $d(10-d)$ y $\binom{10-d}2$ parejas de los tres tipos.
Retiramos las parejas de la recta principal.
Cada secundaria larga contiene $a$ dobles y $b$ unitarios, con $3\le a+b\le4$.
Su masa $2a+b$ no supera $K$.
Como intersecta la principal a lo sumo una vez, necesariamente
$$\max(0,a-(d-A))+\max(0,b-(10-d-B))\le1.$$
Para cada tipo permitido, probamos todas las cantidades enteras dentro del presupuesto restante.
Cada copia retira $\binom a2$, $ab$ y $\binom b2$ parejas.
Las parejas sobrantes son rectas ordinarias de masas cuatro, tres y dos, respectivamente.
Cada espacio lineal efectivo aparece en esta cuenta mediante sus cantidades reales.
Puede haber histogramas adicionales. Los certificamos también.

Para cuatro dobles basta tratar una segunda masa de al menos seis.
Las demás entran en el [teorema de masas cortas](CUATRO_DOBLES_MASAS_CORTAS.md).
Cuatro dobles sobre la principal dejarían como máximo uno sobre cualquier secundaria.
Entonces cada secundaria pesaría hasta cinco.
Así la principal contiene tres dobles y un unitario. Quedan 3, 21 y 15 parejas.
Una secundaria contiene hasta dos dobles. Su masa máxima es seis.
El [inventario especializado](diez_cuatro_dobles.py) admite todos estos tipos.

**Vector objetivo.** Sea $n_s$ la cantidad de secundarias de masa $s$.
En grado $j$ basta restar las contribuciones visibles de rectas a $T(j)=\binom{j+2}{2}$.
Tomamos $T(j)=0$ si $j<0$.
Por la [cuenta de clausuras](../hall/PANALES_GENERICOS.md), el coeficiente es
$$T(j)-T(j-W+K)-\sum_{s\ge3}n_sT(j-W+s),\qquad 0\le j\le W-3.$$
Las correcciones puntuales comienzan después, pues todo punto tiene peso hasta dos.
Por la misma razón, las secundarias ordinarias de masa dos tampoco contribuyen.

**Certificados.** Para cada histograma damos monomios de grado $W-3$.
Sus divisores forman un ideal puro por definición.
La verificación cuenta todos los divisores por grado y compara la fórmula anterior.

| Dobles | Histogramas certificados |
|---|---:|
| Cuatro, con segunda masa seis | 305 |
| Cinco | 1.670 |
| Seis | 2.328 |
| Siete | 2.140 |
| Ocho | 1.192 |
| Nueve | 397 |

Todos los histogramas recibieron un certificado. Esto agota los casos pendientes. □

El [programa general](diez_pesos_binarios.py) reconstruye el inventario.
Los controles independientes usan colas de estados y conteos por columnas.
El [primer control](../hall/rev_diez_cuatro_dobles.py) incluye 480 espacios efectivos.
El [segundo control](../hall/rev_diez_mas_dobles.py) cubre cinco a nueve dobles.
[Primer registro](../hall/rev_diez_cuatro_dobles.log) · [Segundo registro](../hall/rev_diez_mas_dobles.log).
