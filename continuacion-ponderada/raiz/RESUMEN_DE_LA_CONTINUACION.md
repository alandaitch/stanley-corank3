# Qué quedó probado en corrango tres

La pregunta de Stanley sigue abierta para pesos e incidencias arbitrarios.
El objetivo es reproducir ciertos conteos mediante monomios de tres variables.
Hay que incluir todos los divisores de cada monomio elegido.
Todos los monomios maximales deben tener el mismo grado.

Para representar las repeticiones, dibujamos un punto por clase paralela del dual.
Su peso indica cuántos elementos representa.
Una clase doble tiene peso dos. Una clase unitaria tiene peso uno.

| Situación | Alcance demostrado | Control |
|---|---|---|
| Todos los puntos pesan uno | Cualquier geometría. También termina el Algoritmo D original. | [Demostraciones, código y registros](../../continuacion-2026-11-27/LEEME.md) |
| Hasta tres clases dobles y las demás unitarias | Cualquier geometría y cualquier cantidad de unitarios. | [Prueba completa, barridos y 4.660 testigos adicionales](TRES_DOBLES_MASAS_INTERMEDIAS.md) |
| Hasta nueve puntos distintos | Cualquier peso entero positivo en cada punto. | [26.208 certificados y verificador independiente](../local/NUEVE_CON_CUATRO_COLINEALES.md) |
| Diez puntos distintos, con al menos cinco sobre una recta | Todos los pesos. | [Demostración y 190.602.720 combinaciones verificadas](../local/CINCO_ANCLAS_EFECTIVAS.md) |
| Diez puntos, cada uno simple o doble | Cualquier geometría y cualquier cantidad de dobles. | [8.032 ideales verificados](DIEZ_PESOS_UNO_Y_DOS.md) |
| Cuatro clases dobles y las demás unitarias | Basta una segunda masa hasta cinco, desde 24, o tener 397 unitarios. | [Masas pequeñas](CUATRO_DOBLES_MASAS_CORTAS.md) · [Cuatro lápices](CUATRO_DOBLES_Y_RECTAS_PURAS.md) |
| Muchos puntos unitarios y varios pesos arbitrarios | Una cota explícita permite aumentar también las clases múltiples y los tamaños de recta. | [Umbral, demostración y controles](UMBRAL_UNIFORME_PARA_MUCHOS_PESOS.md) |

La masa de una recta suma los pesos de sus puntos.
Para calcular la segunda masa, ordenamos las rectas por masa y contamos empates.

**Qué sigue abierto.** Una demostración general debe abordar diez o más clases con pesos arbitrarios.
Si todos los pesos son uno o dos, harían falta al menos cuatro dobles para fallar.
Incluso con cuatro dobles queda una región pendiente.
Exige hasta 396 unitarios y una segunda masa entre seis y 23.
Otras familias demostradas pueden cubrir partes de esa región.

**Cómo se controló.** Hay pruebas escritas y demostraciones que incorporan enumeraciones finitas.
Instancias independientes escribieron verificadores propios.
En algunos casos compartieron tablas intermedias. Los informes identifican cuáles.
Los ensayos sobre geometrías concretas complementan las demostraciones.
La revisión humana y la evaluación por pares siguen pendientes.

El [índice de resultados](../README.md) enlaza las construcciones y sus registros.
Los [intentos descartados](../INTENTOS.md) incluyen los contraejemplos que hicieron cambiar de método.
