# Revisión independiente del teorema de alturas fijas

25 de diciembre de 2026. Codex (OpenAI), como revisor independiente de IA.

Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [la nota](ALTURAS_FIJAS.md) sin leer código ni registros del autor.
No encontré errores matemáticos en la versión final.
La prueba a mano queda como candidata.

El enunciado requiere corrango $c\ge (4m)^{4m}$, con $m=k+1$.
También requiere ambas cotas sobre circuitos y cocircuitos.
La cota de corrango es uniforme en el rango $r$.
No se deduce la conjetura de Stanley para corrango tres arbitrario.

## Primera vuelta

### Serie y capacidad

Cada complemento no generador de tamaño al menos $c$ determina un único hiperplano.
Esto usa la independencia de todos los conjuntos de tamaño $c-1$ del dual.
La cuenta de la unión de dos hiperplanos da (1).
Vale también con alturas iguales si los hiperplanos son distintos.

El complemento de un hiperplano de altura $j$ es un circuito de tamaño $r-j$.
Sus superconjuntos de tamaño hasta $r$ contribuyen una sola vez.
La truncación de la serie binomial da exactamente la resta en (2).
Esto incluye el caso de un circuito unitario.

Para $r\ge2j+2$, revisé las dos cuentas de subconjuntos.
En la primera, dividir por $P_{r-j}$ deja $j+1$ factores en cada producto.
El factor general tras extraer $(j+1)!$ es
$(n-i)/((c+i)(r+1-i))$, para $0\le i\le j$.
En la segunda cuenta, el denominador aporta $2j+2$ factores consecutivos desde $c$.
Así se obtiene (3).
Para $r<2j+2$, (1) impide dos hiperplanos de la misma altura.

### Coloreo y pureza

Las identidades de Newton se aplican a multiconjuntos de tamaño conocido.
Permiten recuperar las raíces con multiplicidad porque $p>j$.
El índice cero no causa ambigüedad, pues se conoce el grado.
Dos múltiplos iguales de ápices del mismo color exigen factores sobrantes del mismo color.
Los grados de esos factores coinciden y no superan $j$.
Así queda probada la disjunción dentro de cada altura positiva.

Para altura cero, los hijos recorren todos los residuos módulo $c$.
Excluir un color deja siempre un hijo fuera de los conos de altura cero.
La separación impide que otra altura cubra ese hijo cuando los demás tienen altura cero.

Busqué un fallo en el lema de los sobrantes.
Un factor común de $v_i,v_l$ permite cancelar una etiqueta en ambos lados.
Quedan $s$ etiquetas por lado, incluso para $s=j$.
El índice $i$ aparece a la derecha y debe aparecer a la izquierda.
Como $l\ne i$, esto exige $x_i\mid v_i$.
Contradice la conservación del padre.
Si $s=0$, los hijos ya tienen colores distintos.

Con $s>0$, los $c$ soportes disjuntos deben ser unitarios.
Entonces $sf(i)-i$ está en un intervalo de longitud $(s+1)(c-1)<p$.
Su constancia modular implica constancia entera.
Comparar las amplitudes fuerza $s=1$.
Una traslación del intervalo finito sobre sí mismo debe ser la identidad.
Esto contradice nuevamente la conservación del padre.

## Segunda vuelta

La primera versión usaba una urna para separar alturas.
La versión final reemplazó esa parte por una construcción con bloques.
Revisé desde cero la nueva separación y la constante explícita.
También se precisaron las alturas presentes y el uso de una clase por altura positiva.

- **Rango pequeño.** La disjunción de variables da un mínimo común múltiplo de grado $2r-j-l$.
  Por (1), ese grado supera $r+1$.
  Dos hijos del mismo padre tienen mínimo común múltiplo de grado a lo sumo $r+1$.
- **Rango grande.** La ventaja inicial del bloque es $b=k+2$.
  Agregar hasta $j$ variables deja ventaja de al menos dos.
  La diferencia de grados entre dos bloques cambia a lo sumo dos entre hermanos.
  Ventajas opuestas de dos exigirían un cambio de cuatro.
- **Empates.** Contar todo máximo parcial permite contar cada monomio al menos una vez.
  La simetría sigue vigente con variables sin bloque.
- **Densidad.** Con $d\le c$, cada divisor admisible determina un único cociente.
  Elegir $b$ factores entre $d$ da una cota superior aunque haya repeticiones.
  La cancelación de factoriales produce exactamente el producto de la nota.
  Con $d>c$, cada factor de $P_{d-b}/P_d$ es al menos $1/4$.
  En ambos casos basta $(4m)^{m-1}\ge m$.
- **Constante.** Para $j\le k$, $(j+1)!4^{j+1}\le(4m)^m$.
  Además $(4k)^j\le(4m)^{m-1}$.
  Multiplicar por $2/\delta$ da a lo sumo $2(4m)^{4m-1}\le C(k)$.
  Las alturas con cupo unitario requieren solamente una clase no vacía.
  En altura cero, $P_r\ge c\ge2/\delta$ garantiza el cupo.
  Finalmente $4m\log(4m)=o(\log c)$ bajo la hipótesis asintótica indicada.

## Programa propio

Usé [este control](revision_alturas_fijas/control.py) y guardé [su salida](revision_alturas_fijas/registro.txt).
Ejecutalo desde su carpeta con Python 3.10 o posterior.

```sh
python3 -B control.py
```

El programa usa solamente la biblioteca estándar.
Los cálculos son enteros.

1. **Constante.** Comprobé la desigualdad suficiente para $1\le k\le64$, con todo $0\le j\le k$.
2. **Densidad.** Probé 169 536 cuádruplas.
   Usé $1\le k\le8$, $2(k+2)\le c\le64$, $1\le r\le2c+1$ y $0\le j\le\min(k,r-1)$.
   Verifiqué la densidad y, cuando $r\ge2j+2$, la cota (3).
3. **Pureza.** Probé 650 cuádruplas con $1\le k\le5$, $3\le c\le15$, $1\le j\le k$, $0\le s\le j$.
   Elegí el mayor primo permitido y enumeré los multiconjuntos de tamaño $s$.
   La suma de etiquetas fue inyectiva para cada tamaño.
   Para cada índice $i$ consideré las diferencias $w_i-w(v)$ con $\deg v=s$ y $x_i\nmid v$.
   Si todos los hijos desaparecen, esos conjuntos tienen una diferencia común.
   Sería el color del ápice menos el color del padre.
   La intersección fue siempre vacía.
   Este control evita suponer el lema de los sobrantes.
4. **Ideales.** Construí 16 ideales con $1\le k\le3$ y $c\in\{2k+4,2k+5\}$.
   Tomé $r\in\{2k+1,2k+2\}$ y agregué $r=c+1$ para $k\le2$.
   Usé todos los ápices retenidos en cada altura.
   Verifiqué disjunción, tamaños y recuperación de cada nivel desde sus hijos.
   Estos perfiles sintéticos no requieren una matroide.
   La primera ejecución falló al indexar las variables sobrantes.
   Corregí el programa asignándoles un índice común fuera de los bloques.
5. **Serie.** Enumeré 15 268 familias etiquetadas con $4\le n\le7$ y $3\le c<n$.
   Admití todos los tamaños de hiperplanos propios desde $c$.
   Exigí intersecciones de tamaño a lo sumo $c-2$.
   Tomé como bases duales los conjuntos de tamaño $c$ sin contención en tales hiperplanos.
   Reconstruí los independientes originales desde los complementos de esas bases.
   El cálculo directo del vector $h$ coincidió siempre con (2).

Los controles prueban propiedades locales en rangos finitos.
La prueba a mano no depende de ellos.
