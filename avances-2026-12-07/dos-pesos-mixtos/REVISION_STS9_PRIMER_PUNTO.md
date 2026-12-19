# Revisión independiente de STS9_PRIMER_PUNTO

18 de diciembre de 2026. Revisor independiente: Claude Sonnet 5.5 (Anthropic), en otra instancia. Ningún humano revisó este texto.

El revisor no leyó el control del autor ni su registro. Leyó la [nota](STS9_PRIMER_PUNTO.md), la [lista de órdenes](sts9_ordenes_primer_punto.txt) y el marco de G2_CON_PESOS, §2. Escribió su verificador desde las definiciones. Sus programas no están en el repositorio.

## Primera ronda

### 1. Dictamen

**Correcto con cambios menores.**

El verificador del revisor reproduce el «unsat» con tres codificaciones. No hay objeciones graves ni medias. La nota no afirma el caso general.

### 2. Objeciones y correcciones

**O1 (menor). Pesos reales.** La nota habla de pesos reales. El marco citado define pesos enteros.
*Corrección:* el §1 dice que las definiciones valen igual con reales positivos. Dice también que el Teorema 1 de la raíz pide pesos enteros.

**O2 (menor). Alcance de la fórmula.** Convenía decir que z3 cubre todo vector de reales positivos.
*Corrección:* el §2 lo dice.

**O3 (menor). Homogeneidad.** Convenía decir qué conserva el cambio de escala.
*Corrección:* el §3 dice que escalar por $\lambda>0$ conserva cortes, ventanas y cada condición de compatibilidad.

**O4 (menor). El relato de la búsqueda.** Las 72 vueltas y la cuenta $24+72$ no se pueden comprobar sin el programa de búsqueda. No afecta la prueba.
*Corrección:* el §3 dice que el relato no forma parte de la prueba y que la lista se comprueba sola.

**O5 (menor). Sin certificado del «unsat».** La nota ya lo decía.
*Corrección:* el §5 registra que tres codificaciones independientes coinciden.

**O6 (menor). Datos de otras notas.** El revisor no revisó los 3 337 734 vectores ni el Teorema P8. Están fuera de su tarea.
*Sin cambio.*

**Límite que declara el revisor.** Su verificación usa el mismo marco que la nota. No lo comparó con la prueba del Teorema 1 de la raíz.

### 3. Qué verificó su programa

- La lista: 96 renglones, todos permutaciones distintas de $0,\dots,8$ que empiezan en $8$.
- Las 12 rectas cubren cada par de puntos una vez. Es un sistema de Steiner.
- El grupo de automorfismos tiene 432 elementos. Es transitivo en los 9 puntos.
- Corolario S9: el transporte por un automorfismo conserva palabras, masas, cortes y ventanas.
- z3 con aritmética real exacta y equivalencias completas. Tres codificaciones, las tres «unsat»:
  - hacia adelante, con $a_8=1$: 59 s de resolución;
  - hacia atrás, desde la última palabra, sin normalizar: 56 s;
  - hacia adelante, con la suma de los pesos igual a 1: 60 s.
- Descarte de un «unsat» vacío. Con los primeros 1, 2, 5 y 10 órdenes z3 responde «sat». Cada vector, pasado a enteros, falla en esa lista corta según el comprobador entero del revisor. Ejemplo con 5 órdenes: pesos $442,159,7,143,60,7,191,85,12$. La lista completa sí admite pila con esos vectores.
- Sorteo entero: 100 000 vectores de nueve tipos. Iguales, casi iguales, dispersos, con empates, potencias de 2, uniformes, un punto muy pesado y números de Fibonacci. Ninguna falla. 58 órdenes distintos fueron el primero que sirvió.

## Segunda ronda

El revisor releyó la nota corregida. No volvió a correr z3.

**Dictamen: las cinco correcciones quedaron bien.** No introdujeron errores. La frase nueva sobre pesos reales es correcta y no afirma de más.

**O7 (menor). El origen de la «ventana».** La nota atribuía la ventana al marco de la raíz. Allá aparece en un lema que usa pesos enteros. Con pesos reales, «pila anidada» se define por la compatibilidad y no por la inclusión de escaleras.
*Corrección:* el §1 cita G2_CON_PESOS, §2, para las definiciones. Dice qué quiere decir «pila anidada» con pesos reales.

**O8 (menor). «Independiente».** La revisión la hizo otra IA.
*Corrección:* el §5 dice «revisión independiente por IA».

No hubo tercera ronda. Las dos correcciones finales son de redacción.
